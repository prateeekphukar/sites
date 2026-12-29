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

TITLE = 'Event Seating Pair Constraint Audit'
INPUTS = ['seating', 'constraints']

def run(seating,constraints,now):
    ss=rows(seating,"event revision guest attending table seat_id assignment_id snapshot_at evidence")
    cc=rows(constraints,"event revision guest_a guest_b relation constraint_id at evidence")
    sg=group(ss,lambda r:(r['event'],r['guest']))
    versions={k:{r['revision'] for r in g} for k,g in group(ss,lambda r:r['event']).items()}
    refs=duplicates(ss+cc,lambda r:r['evidence'])
    seats=duplicates([r for r in ss if r['attending']=='yes'],lambda r:(r['event'],r['seat_id']))
    aids=duplicates(ss,lambda r:r['assignment_id'])
    ids=duplicates(cc,lambda r:r['constraint_id'])
    key=lambda r:(r['event'],*sorted((r['guest_a'],r['guest_b'])))
    valid={};held=[]
    for k,g in sorted(sg.items()):
        try:
            require(*k)
            if len(g)!=1:raise ValueError()
            r=g[0];require(r['assignment_id'],r['revision'],r['evidence'])
            if r['assignment_id'] in aids or r['evidence'] in refs or len(versions[k[0]])!=1 or stamp(r['snapshot_at'])!=now:raise ValueError()
            if r['attending']=='no' and not r['table'] and not r['seat_id']:continue
            if r['attending']!='yes':raise ValueError()
            require(r['table'],r['seat_id'])
            if (r['event'],r['seat_id']) in seats:raise ValueError()
            valid[k]=r
        except (ValueError,OverflowError):held.append(list(k))
    out=[]
    for k,g in sorted(group(cc,key).items()):
        status='hold_invalid'
        try:
            require(*k)
            if len(g)!=1:status='hold_duplicate_or_conflict'
            else:
                r=g[0];require(r['constraint_id'],r['revision'],r['evidence'])
                if k[1]==k[2] or r['constraint_id'] in ids or r['evidence'] in refs or stamp(r['at'])>now or r['relation'] not in {'together','apart'}:raise ValueError()
                a,b=valid.get((k[0],k[1])),valid.get((k[0],k[2]))
                if not a or not b:status='hold_unknown_assignment'
                elif r['revision']!=a['revision'] or r['revision']!=b['revision']:status='hold_revision'
                else:
                    together=a['table']==b['table']
                    status='satisfied' if together==(r['relation']=='together') else 'violated'
        except (ValueError,OverflowError):pass
        out.append({'event':k[0],'pair':list(k[1:]),'status':status})
    return {'pairs':out,'held_seating':held,**summary([r['status'] for r in out]+['hold_seating']*len(held),{'satisfied'})}

if __name__ == "__main__": main()
