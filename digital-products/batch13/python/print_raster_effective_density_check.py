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

TITLE = 'Print raster effective density check'
INPUTS = ['requirements', 'placements']

def run(requirements,placements,now):
    rr=rows(requirements,"placement_id asset_id version min_ppi_x min_ppi_y snapshot_at evidence_ref")
    pp=rows(placements,"record_id placement_id asset_id version effective_px_width effective_px_height placed_width placed_height unit recorded_at evidence_ref")
    rg=group(rr,lambda r:r['placement_id']);pg=group(pp,lambda r:r['placement_id']);ids=duplicates(pp,lambda r:r['record_id']);refs=duplicates(rr+pp,lambda r:r['evidence_ref']);out={}
    for pid in sorted(set(rg)|set(pg)):
        r,p=rg[pid],pg[pid];status='hold_invalid';metrics=None
        try:
            require(pid)
            if len(r)>1 or len(p)>1: status='hold_duplicate'
            elif not r: status='unexpected_placement'
            else:
                q=r[0];require(q['asset_id'],q['version'],q['evidence_ref'])
                if q['evidence_ref'] in refs or stamp(q['snapshot_at'])!=now: raise ValueError()
                minx,miny=quantity(q['min_ppi_x'],True),quantity(q['min_ppi_y'],True)
                if not p: status='missing_placement'
                else:
                    x=p[0];require(x['record_id'],x['evidence_ref'],x['asset_id'],x['version'])
                    if x['record_id'] in ids or x['evidence_ref'] in refs or stamp(x['recorded_at'])>now: raise ValueError()
                    if (x['asset_id'],x['version'])!=(q['asset_id'],q['version']): status='hold_asset_or_version'
                    elif x['unit'] not in {'in','mm'}: status='hold_unsupported_unit'
                    else:
                        w,h=quantity(x['placed_width'],True),quantity(x['placed_height'],True)
                        px,py=number(x['effective_px_width'],1),number(x['effective_px_height'],1)
                        mult=Decimal("25.4") if x['unit']=='mm' else Decimal(1)
                        # Compare unrounded ratios using exact cross-multiplication.
                        ax,ay=Decimal(px)*mult,Decimal(py)*mult
                        passx,passy=ax>=minx*w,ay>=miny*h
                        metrics={'ppi_x':fmt(ax/w),'ppi_y':fmt(ay/h),'min_ppi_x':fmt(minx),'min_ppi_y':fmt(miny),'x_meets_entered_minimum':passx,'y_meets_entered_minimum':passy}
                        status='meets_entered_thresholds' if passx and passy else 'below_entered_threshold'
        except ValueError: pass
        out[pid]={'status':status,'metrics':metrics}
    return {'placements':out,**summary([x['status'] for x in out.values()],{'meets_entered_thresholds'})}

if __name__ == "__main__": main()
