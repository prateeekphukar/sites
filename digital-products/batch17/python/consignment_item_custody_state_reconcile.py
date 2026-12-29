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

TITLE = 'Consignment Item Custody State Reconcile'
INPUTS = ['authority', 'events']

def run(authority,events,now):
    aa=rows(authority,"item owner version intake_venue allowed_venues authority_id approved snapshot_at evidence")
    ee=rows(events,"item owner version event_id kind from_state from_venue to_state to_venue occurred_at evidence")
    ag=group(aa,lambda r:r['item']);eg=group(ee,lambda r:r['item'])
    refs=duplicates(aa+ee,lambda r:r['evidence']);aids=duplicates(aa,lambda r:r['authority_id']);eids=duplicates(ee,lambda r:r['event_id'])
    out=[]
    for k in sorted(set(ag)|set(eg)):
        a,e=ag[k],eg[k];status='hold_invalid';state=venue=None;owner=None;recorded=0
        try:
            require(k)
            if len(a)!=1:status='hold_missing_or_duplicate_authority'
            else:
                q=a[0];require(q['owner'],q['version'],q['intake_venue'],q['authority_id'],q['evidence'])
                owner=q['owner'];allowed=[v.strip() for v in q['allowed_venues'].split(';')]
                if not all(allowed) or len(set(allowed))!=len(allowed) or 'NONE' in allowed or q['intake_venue'] not in allowed or q['authority_id'] in aids or q['evidence'] in refs or q['approved']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
                ordered=[];seen_times=set()
                for x in e:
                    require(x['event_id'],x['evidence'],x['from_state'],x['from_venue'],x['to_state'],x['to_venue'])
                    at=stamp(x['occurred_at'])
                    if x['event_id'] in eids or x['evidence'] in refs or x['owner']!=owner or x['version']!=q['version'] or at>now or at in seen_times:raise ValueError()
                    seen_times.add(at);ordered.append((at,x))
                prev=('not_received','NONE')
                for at,x in sorted(ordered,key=lambda t:t[0]):
                    old=(x['from_state'],x['from_venue']);new=(x['to_state'],x['to_venue'])
                    if old!=prev:raise ValueError()
                    kind=x['kind']
                    allowed_transition=(kind=='intake' and old==('not_received','NONE') and new==('held',q['intake_venue'])) or (kind=='transfer' and old[0]=='held' and new[0]=='held' and new[1] in allowed and new[1]!=old[1]) or (kind in {'sold','returned'} and old[0]=='held' and new==(kind,'NONE'))
                    if not allowed_transition:raise ValueError()
                    prev=new
                state,venue=prev;recorded=len(ordered);status='recorded_chain' if ordered else 'no_event_recorded'
        except (ValueError,OverflowError):pass
        out.append({'item':k,'owner':owner,'recorded_state':state,'recorded_venue':venue,'recorded_events':recorded,'status':status})
    return {'items':out,**summary([r['status'] for r in out],{'recorded_chain'})}

if __name__ == "__main__": main()
