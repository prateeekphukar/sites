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

TITLE = 'In Kind Purpose Disposition Evidence Reconcile'
INPUTS = ['lots', 'events']

def run(lots,events,now):
    ll=rows(lots,"lot item version unit purpose destinations approved_qty approval_id approved snapshot_at evidence")
    ee=rows(events,"lot item version unit purpose destination handoff_id event_id stage quantity observed_at evidence")
    lg=group(ll,lambda r:r['lot']);eg=group(ee,lambda r:r['lot'])
    refs=duplicates(ll+ee,lambda r:r['evidence']);aids=duplicates(ll,lambda r:r['approval_id']);eids=duplicates(ee,lambda r:r['event_id'])
    handoff_lots=group(ee,lambda r:r['handoff_id'])
    out=[]
    order={'assigned':0,'sent':1,'received':2}
    for k in sorted(set(lg)|set(eg)):
        l,e=lg[k],eg[k];status='hold_invalid';approved=None;confirmed=None;remain=None;item=unit=purpose=None;pending=0
        try:
            require(k)
            if len(l)!=1:status='hold_missing_or_duplicate_lot'
            else:
                q=l[0];require(q['item'],q['version'],q['unit'],q['purpose'],q['approval_id'],q['evidence'])
                item,unit,purpose=q['item'],q['unit'],q['purpose']
                dest=[x.strip() for x in q['destinations'].split(';')]
                if not all(dest) or len(set(dest))!=len(dest) or q['approval_id'] in aids or q['evidence'] in refs or q['approved']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
                approved=number(q['approved_qty'],1);total=0
                for h,grouped in group(e,lambda r:r['handoff_id']).items():
                    require(h)
                    if {x['lot'] for x in handoff_lots[h]}!={k}:raise ValueError()
                    stages={};identity=set()
                    for x in grouped:
                        require(x['destination'],x['event_id'],x['evidence'])
                        if x['event_id'] in eids or x['evidence'] in refs or any(x[f]!=q[f] for f in ['item','version','unit','purpose']) or x['destination'] not in dest or x['stage'] not in order or x['stage'] in stages:raise ValueError()
                        at=stamp(x['observed_at'])
                        if at>now:raise ValueError()
                        n=number(x['quantity'],1);identity.add((x['destination'],n));stages[x['stage']]=(at,n)
                    if len(identity)!=1 or any(stages[a][0]>stages[b][0] for a in stages for b in stages if order[a]<order[b]):raise ValueError()
                    if 'received' in stages:total+=stages['received'][1]
                    else:pending+=1
                if total>approved:status='hold_overdraw'
                else:
                    confirmed=total;remain=approved-total
                    status='pending_evidence' if pending else ('fully_recorded' if remain==0 else 'outstanding')
        except (ValueError,OverflowError):pass
        out.append({'lot':k,'item':item,'unit':unit,'purpose':purpose,'approved':approved,'confirmed_received':confirmed,'remaining_recorded':remain,'pending_handoffs':pending,'status':status})
    return {'lots':out,**summary([r['status'] for r in out],{'fully_recorded'})}

if __name__ == "__main__": main()
