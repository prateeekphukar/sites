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

TITLE = 'Product photo shot variant coverage'
INPUTS = ['required', 'captures']

def run(required,captures,now):
    rr=rows(required,"sku variant angle role version required snapshot_at evidence_ref")
    cc=rows(captures,"capture_id sku variant angle role version asset_alias captured_at evidence_ref")
    key=lambda r:(r['sku'],r['variant'],r['angle'],r['role'])
    rg=group(rr,key);cg=group(cc,key); ids=duplicates(cc,lambda r:r['capture_id']); assets=duplicates(cc,lambda r:r['asset_alias']); refs=duplicates(rr+cc,lambda r:r['evidence_ref'])
    out=[];denom=0;covered=0;uncertain=False
    for k in sorted(set(rg)|set(cg)):
        r,c=rg[k],cg[k];status='hold_invalid';required_flag=None
        if r:
            flags={x['required'] for x in r}
            if flags=={'yes'}: required_flag=True;denom+=1
            elif flags=={'no'}: required_flag=False
            else: uncertain=True
        try:
            require(*k)
            if len(r)>1 or len(c)>1: status='hold_duplicate_shot'
            elif not r: status='unexpected_capture'
            else:
                q=r[0];require(q['version'],q['evidence_ref'])
                if q['required'] not in {'yes','no'} or q['evidence_ref'] in refs or stamp(q['snapshot_at'])!=now: raise ValueError()
                if not c: status='missing_required' if required_flag else 'optional_not_recorded'
                else:
                    x=c[0];require(x['capture_id'],x['asset_alias'],x['evidence_ref'])
                    if x['capture_id'] in ids or x['asset_alias'] in assets or x['evidence_ref'] in refs: status='hold_reused_capture_evidence'
                    elif x['version']!=q['version']: status='hold_version_mismatch'
                    elif stamp(x['captured_at'])>now: raise ValueError()
                    else:
                        status='capture_recorded'
                        if required_flag: covered+=1
        except ValueError: pass
        out.append({'sku':k[0],'variant':k[1],'angle':k[2],'role':k[3],'required':required_flag,'status':status})
    gate=bool(denom) and not uncertain and covered==denom and all(x['status'] in {'capture_recorded','optional_not_recorded'} for x in out)
    return {'shots':out,'required_distinct_keys':None if uncertain else denom,'required_capture_records':covered,'coverage_fraction':fmt(Decimal(covered)/denom) if denom and not uncertain else None,'all_aligned':gate,'counts':dict(sorted(Counter(x['status'] for x in out).items()))}

if __name__ == "__main__": main()
