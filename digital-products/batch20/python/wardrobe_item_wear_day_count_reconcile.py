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

TITLE = 'Wardrobe Item Wear Day Count Reconcile'
INPUTS = ['intervals', 'events']

from datetime import date
def day(s):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}",s):raise ValueError()
    return date.fromisoformat(s)
def run(intervals,events,now):
    ii=rows(intervals,"item category revision start_date end_date opening_count closing_count complete_log zero_events_affirmed interval_admin snapshot_at evidence")
    ee=rows(events,"item category revision wear_date event_id observed_at evidence")
    key=lambda r:r['item'];ig=group(ii,key);eg=group(ee,key)
    refs=duplicates(ii+ee,lambda r:r['evidence']);iids=duplicates(ii,lambda r:r['interval_admin']);eids=duplicates(ee,lambda r:r['event_id'])
    out=[]
    for k in sorted(set(ig)|set(eg)):
        i,e=ig[k],eg[k];status='hold_invalid';cat=None;opening=closing=seen=calculated=diff=None
        try:
            require(k)
            if len(i)!=1:status='hold_missing_or_duplicate_interval'
            else:
                q=i[0];require(q['category'],q['revision'],q['interval_admin'],q['evidence'])
                cat=q['category']
                if q['interval_admin'] in iids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now or q['complete_log']!='yes' or q['zero_events_affirmed'] not in {'yes','no'}:raise ValueError()
                start,end=day(q['start_date']),day(q['end_date'])
                if not start<=end<=now.date():raise ValueError()
                opening=number(q['opening_count']);closing=number(q['closing_count'])
                if (not e and q['zero_events_affirmed']!='yes') or (e and q['zero_events_affirmed']=='yes'):status='hold_zero_affirmation_conflict'
                else:
                    dates=set()
                    for r in e:
                        require(r['event_id'],r['evidence'])
                        if r['event_id'] in eids or r['evidence'] in refs or r['category']!=cat or r['revision']!=q['revision'] or stamp(r['observed_at'])>now:raise ValueError()
                        d=day(r['wear_date'])
                        if d in dates:status='hold_duplicate_wear_day';raise ValueError()
                        if not start<=d<=end:status='hold_outside_window';raise ValueError()
                        dates.add(d)
                    seen=len(dates);calculated=opening+seen;diff=calculated-closing;status='aligned' if diff==0 else 'variance'
        except (ValueError,OverflowError):pass
        out.append({'item':k,'category':cat,'opening_count':opening,'closing_count':closing,'evidenced_wear_days':seen,'calculated_closing':calculated,'difference':diff,'status':status})
    return {'items':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
