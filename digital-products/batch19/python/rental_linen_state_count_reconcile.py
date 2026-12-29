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

TITLE = 'Rental Linen State Count Reconcile'
INPUTS = ['snapshots', 'buckets']

BUCKETS={'available_clean','in_use','away_laundry','withdrawn'}
def run(snapshots,buckets,now):
    ss=rows(snapshots,"property snapshot revision linen_kind unit total_count snapshot_admin snapshot_at evidence")
    bb=rows(buckets,"property snapshot revision linen_kind unit bucket count bucket_admin snapshot_at evidence")
    key=lambda r:(r['property'],r['snapshot'],r['linen_kind'])
    sg=group(ss,key);bg=group(bb,key);refs=duplicates(ss+bb,lambda r:r['evidence'])
    sids=duplicates(ss,lambda r:r['snapshot_admin']);bids=duplicates(bb,lambda r:r['bucket_admin'])
    versions={k:{r['revision'] for r in g} for k,g in group(ss,lambda r:(r['property'],r['snapshot'])).items()}
    out=[]
    for k in sorted(set(sg)|set(bg)):
        s,b=sg[k],bg[k];valid=False;unit=None;total=None;results=[];subtotal=0;known=0
        declared=bool(s) and all(k)
        try:
            require(*k)
            if len(s)!=1:raise ValueError()
            q=s[0];require(q['revision'],q['unit'],q['snapshot_admin'],q['evidence'])
            if q['snapshot_admin'] in sids or q['evidence'] in refs or len(versions[k[:2]])!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
            total=number(q['total_count']);unit=q['unit'];valid=True
        except (ValueError,OverflowError):pass
        g=group(b,lambda r:r['bucket'])
        for state in sorted((BUCKETS if declared else set())|set(g)):
            records=g[state];status='hold_invalid';n=None
            try:
                if state not in BUCKETS:status='hold_unknown_bucket'
                elif not valid:status='hold_snapshot'
                elif not records:status='missing_bucket'
                elif len(records)!=1:status='hold_duplicate_bucket'
                else:
                    x=records[0];require(x['bucket_admin'],x['evidence'])
                    if x['bucket_admin'] in bids or x['evidence'] in refs or x['revision']!=q['revision'] or x['unit']!=unit or stamp(x['snapshot_at'])!=now:raise ValueError()
                    n=number(x['count']);subtotal+=n;known+=1;status='recorded'
            except (ValueError,OverflowError):pass
            results.append({'bucket':state,'count':n,'status':status})
        complete=valid and known==4 and all(r['status']=='recorded' for r in results)
        diff=subtotal-total if complete else None
        out.append({'property':k[0],'snapshot':k[1],'linen_kind':k[2],'unit':unit,'declared_total':total,'required_buckets':4 if declared else 0,'recorded_buckets':known,'bucket_sum':subtotal if complete else None,'difference':diff,'buckets':results,'status':'aligned' if complete and diff==0 else 'variance' if complete else 'hold_incomplete'})
    return {'snapshots':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
