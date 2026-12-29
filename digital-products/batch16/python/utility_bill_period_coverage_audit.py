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

TITLE = 'Utility Bill Period Coverage Audit'
INPUTS = ['windows', 'bills']

from datetime import date
def day(s):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}",s):raise ValueError()
    return date.fromisoformat(s)
def run(windows,bills,now):
    ww=rows(windows,"service cycle version unit start end window_id snapshot_at evidence")
    bb=rows(bills,"service cycle version unit start end bill_id observed_at evidence")
    key=lambda r:(r['service'],r['cycle'])
    wg=group(ww,key);bg=group(bb,key)
    refs=duplicates(ww+bb,lambda r:r['evidence']);wids=duplicates(ww,lambda r:r['window_id']);bids=duplicates(bb,lambda r:r['bill_id'])
    out=[]
    for k in sorted(set(wg)|set(bg)):
        w,b=wg[k],bg[k];status='hold_invalid';unit=None;expected=covered=None;gaps=[];overlaps=[]
        try:
            require(*k)
            if len(w)!=1:status='hold_missing_or_duplicate_window'
            else:
                q=w[0];require(q['window_id'],q['version'],q['unit'],q['evidence']);unit=q['unit']
                if q['window_id'] in wids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
                start,end=day(q['start']),day(q['end'])
                if start>=end or end>now.date():raise ValueError()
                expected=(end-start).days;points=Counter({start:0,end:0})
                for r in b:
                    require(r['bill_id'],r['evidence'])
                    if r['bill_id'] in bids or r['evidence'] in refs or r['version']!=q['version'] or r['unit']!=unit or stamp(r['observed_at'])>now:raise ValueError()
                    a,z=day(r['start']),day(r['end'])
                    if not start<=a<z<=end:raise ValueError()
                    points[a]+=1;points[z]-=1
                depth=0;prior=start;covered=0
                for d in sorted(points):
                    if d>prior:
                        days=(d-prior).days;segment={'start':prior.isoformat(),'end':d.isoformat(),'days':days}
                        if depth==0:gaps.append(segment)
                        else:
                            covered+=days
                            if depth>1:overlaps.append({**segment,'active_bills':depth})
                    depth+=points[d];prior=d
                status='aligned' if not gaps and not overlaps else 'hold_gap_or_overlap'
        except (ValueError,OverflowError):pass
        out.append({'service':k[0],'cycle':k[1],'unit':unit,'expected_days':expected,'covered_union_days':covered,'gaps':gaps,'overlaps':overlaps,'status':status})
    return {'periods':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
