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
        return [{k:v.strip() for k,v in r.items()} for r in data if any(v.strip() for v in r.values())]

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

TITLE = 'Sewing Fabric Piece Reservation Check'
INPUTS = ['pieces', 'reservations']

def run(pieces,reservations,now):
    pp=rows(pieces,"piece version unit length width piece_admin snapshot_at evidence")
    rr=rows(reservations,"piece version unit reserved_length required_width reservation_id observed_at evidence")
    pg=group(pp,lambda r:r['piece']);rg=group(rr,lambda r:r['piece']);refs=duplicates(pp+rr,lambda r:r['evidence'])
    pids=duplicates(pp,lambda r:r['piece_admin']);rids=duplicates(rr,lambda r:r['reservation_id'])
    out=[]
    for k in sorted(set(pg)|set(rg)):
        p,r=pg[k],rg[k];status='hold_invalid';length=width=unit=reserved=remaining=None;width_excess=[]
        try:
            require(k)
            if len(p)!=1:status='hold_missing_or_duplicate_piece'
            else:
                q=p[0];require(q['version'],q['piece_admin'],q['evidence'])
                if q['unit'] not in {'mm','cm'} or q['piece_admin'] in pids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
                unit=q['unit'];length=number(q['length']);width=number(q['width'],1)
                total=0
                for x in r:
                    require(x['reservation_id'],x['evidence'])
                    if x['reservation_id'] in rids or x['evidence'] in refs or x['unit']!=unit or x['version']!=q['version'] or stamp(x['observed_at'])>now:raise ValueError()
                    total+=number(x['reserved_length'],1)
                    if number(x['required_width'],1)>width:width_excess.append(x['reservation_id'])
                if total>length:status='hold_length_overbooked'
                elif width_excess:status='hold_width_excess'
                else:
                    reserved=total;remaining=length-total;status='recorded_within_limits'
        except (ValueError,OverflowError):pass
        out.append({'piece':k,'unit':unit,'available_length':length,'available_width':width,'reserved_length':reserved,'remaining_length':remaining,'width_excess_ids':sorted(width_excess),'status':status})
    return {'pieces':out,**summary([r['status'] for r in out],{'recorded_within_limits'})}

if __name__ == "__main__": main()
