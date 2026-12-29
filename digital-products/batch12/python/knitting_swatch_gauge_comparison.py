"""Peedeefff original, standalone offline evidence review; no side effects."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, getcontext, ROUND_HALF_EVEN
getcontext().prec=50
getcontext().rounding=ROUND_HALF_EVEN

def rows(path, fields):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames) or not set(fields.split()) <= set(reader.fieldnames):
            raise ValueError("missing or duplicate headers")
        data = list(reader)
        if any(None in r or any(v is None for v in r.values()) for r in data):
            raise ValueError("malformed CSV row")
        return [{k:v.strip() for k,v in r.items()} for r in data]

def stamp(value):
    d = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if d.tzinfo is None or d.utcoffset() is None: raise ValueError("explicit timezone required")
    return d.astimezone(timezone.utc)

def number(value, minimum=0, maximum=1000000000):
    if not value or not value.isascii() or not value.isdigit() or len(value)>10: raise ValueError("integer required")
    n=int(value)
    if not minimum<=n<=maximum: raise ValueError("out of bounds")
    return n

def require(*fields):
    if not all(fields): raise ValueError("blank identifier/evidence")

def group(records, key):
    out=defaultdict(list)
    for r in records: out[key(r)].append(r)
    return out

def duplicates(records,key):
    return {k for k,v in group(records,key).items() if not k or len(v)>1}

def summary(statuses, good):
    counts=dict(sorted(Counter(statuses).items()))
    return {"counts":counts,"all_aligned":bool(statuses) and all(s in good for s in statuses)}

def main():
    p=argparse.ArgumentParser(description=TITLE)
    for name in INPUTS: p.add_argument(name)
    p.add_argument("--as-of",required=True,help="Explicit timezone-aware snapshot cutoff")
    a=p.parse_args()
    try: result=run(*(getattr(a,n) for n in INPUTS), stamp(a.as_of))
    except (ValueError, OSError, OverflowError, csv.Error, InvalidOperation):
        p.exit(2,"Invalid input: check CSV headers, cutoff timezone and values.\n")
    print(json.dumps(result,indent=2,sort_keys=True))

def quantity(value, positive=False):
    # Decimal input up to six fractional digits, no float or scientific notation.
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,6})?",value): raise ValueError("decimal quantity required")
    n=Decimal(value)
    if not 0<=n<=Decimal(1000000000) or (positive and n==0): raise ValueError("quantity out of bounds")
    return n

def fmt(n):
    # Fixed six fractional digits, half-even; zero remains numeric-looking string.
    return format(n.quantize(Decimal("0.000001")), "f")

TITLE = 'Knitting swatch gauge comparison'
INPUTS = ['targets', 'swatches']

def run(targets,swatches,now):
    tt=rows(targets,"swatch_id version unit target_stitches stitch_ref_span target_rows row_ref_span snapshot_at evidence_ref")
    ss=rows(swatches,"record_id swatch_id version unit stitch_count stitch_span row_count row_span observed_at evidence_ref")
    tg=group(tt,lambda r:r['swatch_id']); sg=group(ss,lambda r:r['swatch_id'])
    ids=duplicates(ss,lambda r:r['record_id']); refs=duplicates(tt+ss,lambda r:r['evidence_ref']);out={}
    for sid in sorted(set(tg)|set(sg)):
        t,s=tg[sid],sg[sid];status='hold_invalid';values={}
        try:
            require(sid)
            if len(t)>1 or len(s)>1: status='hold_duplicate'
            elif not t: status='unexpected_swatch'
            else:
                q=t[0]; require(q['version'],q['unit'],q['evidence_ref'])
                if stamp(q['snapshot_at'])!=now or q['evidence_ref'] in refs: raise ValueError()
                ts=number(q['target_stitches'],1); tr=number(q['target_rows'],1); sx=quantity(q['stitch_ref_span'],True); rx=quantity(q['row_ref_span'],True)
                if not s: status='missing_observation'
                else:
                    x=s[0];require(x['record_id'],x['evidence_ref'])
                    if x['record_id'] in ids or x['evidence_ref'] in refs or stamp(x['observed_at'])>now: raise ValueError()
                    if (x['version'],x['unit'])!=(q['version'],q['unit']): status='hold_version_or_unit'
                    else:
                        stitches=number(x['stitch_count'],1); rows_n=number(x['row_count'],1)
                        sw=quantity(x['stitch_span'],True); rh=quantity(x['row_span'],True)
                        ns=Decimal(stitches)*sx/sw; nr=Decimal(rows_n)*rx/rh
                        values={'unit':q['unit'],'stitch_reference_span':fmt(sx),'row_reference_span':fmt(rx),'normalized_stitches':fmt(ns),'normalized_rows':fmt(nr),'signed_stitch_deviation':fmt(ns-ts),'signed_row_deviation':fmt(nr-tr)}
                        status='compared'
        except ValueError: values={}
        out[sid]={'status':status,'comparison':values or None}
    return {'swatches':out,'counts':dict(sorted(Counter(x['status'] for x in out.values()).items()))}

if __name__ == "__main__": main()
