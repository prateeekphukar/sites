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

TITLE = 'Event Confirmed Meal Count Reconcile'
INPUTS = ['guests', 'tally']

def run(guests,tally,now):
    gg=rows(guests,"event revision guest rsvp meal_code confirmation_id at evidence")
    tt=rows(tally,"event revision meal_code recorded_count tally_id snapshot_at evidence")
    key=lambda r:(r['event'],r['meal_code'])
    tg=group(tt,key);refs=duplicates(gg+tt,lambda r:r['evidence'])
    gids=duplicates(gg,lambda r:r['confirmation_id']);tids=duplicates(tt,lambda r:r['tally_id'])
    versions={k:{r['revision'] for r in g} for k,g in group(gg+tt,lambda r:r['event']).items()}
    actual=Counter();held=[];unknown=set()
    for k,g in sorted(group(gg,lambda r:(r['event'],r['guest'])).items()):
        try:
            require(*k)
            if len(g)!=1:raise ValueError()
            r=g[0];require(r['revision'],r['confirmation_id'],r['evidence'])
            if r['confirmation_id'] in gids or r['evidence'] in refs or len(versions[k[0]])!=1 or stamp(r['at'])>now or r['rsvp'] not in {'confirmed','declined'}:raise ValueError()
            if r['rsvp']=='confirmed':
                if r['meal_code']=='none':continue
                if r['meal_code']=='pending':raise ValueError()
                require(r['meal_code']); meal=key(r)
                if meal not in tg:raise ValueError()
                actual[meal]+=1
        except (ValueError,OverflowError):
            held.append(list(k));unknown.add(k[0])
    out=[]
    for k in sorted(set(tg)|set(actual)):
        g=tg[k];status='hold_invalid';recorded=None;delta=None
        try:
            require(*k)
            if len(g)!=1:raise ValueError()
            r=g[0];require(r['revision'],r['tally_id'],r['evidence'])
            if r['tally_id'] in tids or r['evidence'] in refs or len(versions[k[0]])!=1 or stamp(r['snapshot_at'])!=now:raise ValueError()
            recorded=number(r['recorded_count'])
            if k[0] in unknown:status='hold_unresolved_guest'
            else:
                delta=actual[k]-recorded;status='aligned' if delta==0 else 'variance'
        except (ValueError,OverflowError):pass
        out.append({'event':k[0],'meal_code':k[1],'confirmed_known':actual[k],'recorded_count':recorded,'difference':delta,'status':status})
    return {'meal_counts':out,'held_guests':held,**summary([r['status'] for r in out]+['hold_guest']*len(held),{'aligned'})}

if __name__ == "__main__": main()
