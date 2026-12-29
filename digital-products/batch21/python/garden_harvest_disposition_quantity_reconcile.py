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

TITLE = 'Garden Harvest Disposition Quantity Reconcile'
INPUTS = ['batches', 'dispositions']

def measure(x,unit):return Decimal(number(x)) if unit=='count' else quantity(x)
def run(batches,dispositions,now):
    bb=rows(batches,"batch revision crop unit harvested_total complete_log zero_events_affirmed batch_admin evidence_from snapshot_at evidence")
    dd=rows(dispositions,"batch revision crop unit disposition_key category amount observation_id observed_at evidence")
    bg=group(bb,lambda r:r['batch']);dg=group(dd,lambda r:r['batch'])
    refs=duplicates(bb+dd,lambda r:r['evidence']);bids=duplicates(bb,lambda r:r['batch_admin']);oids=duplicates(dd,lambda r:r['observation_id'])
    keys=duplicates(dd,lambda r:(r['batch'],r['disposition_key']))
    out=[]
    for k in sorted(set(bg)|set(dg)):
        b,d=bg[k],dg[k];unit=total=allocated=remaining=None;status='hold_invalid';by_category={}
        try:
            require(k)
            if len(b)!=1:status='hold_missing_or_duplicate_batch'
            else:
                q=b[0];require(q['revision'],q['crop'],q['batch_admin'],q['evidence'])
                if q['batch_admin'] in bids or q['evidence'] in refs or q['unit'] not in {'kg','g','lb','count'} or q['complete_log']!='yes' or q['zero_events_affirmed'] not in {'yes','no'} or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                unit=q['unit'];total=measure(q['harvested_total'],unit)
                if (not d and q['zero_events_affirmed']!='yes') or (d and q['zero_events_affirmed']=='yes'):status='hold_zero_affirmation_conflict'
                else:
                    cat=defaultdict(Decimal)
                    for x in d:
                        require(x['disposition_key'],x['observation_id'],x['evidence'])
                        if (k,x['disposition_key']) in keys or x['observation_id'] in oids or x['evidence'] in refs or any(x[f]!=q[f] for f in ['revision','crop','unit']) or not floor<=stamp(x['observed_at'])<=now or x['category'] not in {'retained','shared','recorded_loss','other'}:raise ValueError()
                        cat[x['category']]+=measure(x['amount'],unit)
                    allocated=sum(cat.values(),Decimal(0));remaining=total-allocated;by_category={c:fmt(n) for c,n in sorted(cat.items())}
                    status='hold_overallocation' if remaining<0 else 'aligned' if remaining==0 else 'recorded_remainder'
        except (ValueError,OverflowError,InvalidOperation):pass
        out.append({'batch':k,'unit':unit,'harvested_total':fmt(total) if total is not None else None,'allocated':fmt(allocated) if allocated is not None else None,'difference_remaining':fmt(remaining) if remaining is not None else None,'recorded_by_category':by_category,'status':status})
    return {'batches':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
