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

TITLE = 'Software Named Seat Entitlement Audit'
INPUTS = ['plans', 'seats']

def run(plans,seats,now):
    pp=rows(plans,"workspace plan version allowance entitlement_id approved snapshot_at evidence")
    ss=rows(seats,"workspace plan version seat user state assignment_id observed_at evidence")
    key=lambda r:(r['workspace'],r['plan'])
    pg=group(pp,key);sg=group(ss,key);refs=duplicates(pp+ss,lambda r:r['evidence'])
    eids=duplicates(pp,lambda r:r['entitlement_id']);aids=duplicates(ss,lambda r:r['assignment_id'])
    seat_ids=duplicates(ss,lambda r:(r['workspace'],r['seat']))
    accounts=duplicates([r for r in ss if r['state']=='active'],lambda r:(*key(r),r['user']))
    out=[];detail=[]
    for k in sorted(set(pg)|set(sg)):
        p,s=pg[k],sg[k];allow=None;active=0;unresolved=0;status='hold_plan';delta=None
        try:
            require(*k)
            if len(p)!=1:raise ValueError()
            q=p[0];require(q['version'],q['entitlement_id'],q['evidence'])
            if q['entitlement_id'] in eids or q['evidence'] in refs or q['approved']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
            allow=number(q['allowance'])
        except (ValueError,OverflowError):pass
        for r in s:
            state='hold_plan'
            if allow is not None:
                state='hold_assignment'
                try:
                    require(r['seat'],r['assignment_id'],r['user'],r['evidence'])
                    if (r['workspace'],r['seat']) in seat_ids or r['assignment_id'] in aids or r['evidence'] in refs or r['version']!=p[0]['version'] or stamp(r['observed_at'])>now:raise ValueError()
                    if r['state']=='active':
                        if (*k,r['user']) in accounts:raise ValueError()
                        state='active';active+=1
                    elif r['state']=='inactive':state='inactive'
                    elif r['state']=='pending':state='hold_pending'
                except (ValueError,OverflowError):pass
            if state.startswith('hold'):unresolved+=1
            detail.append({'workspace':k[0],'plan':k[1],'seat':r['seat'],'status':state})
        if allow is not None:
            if unresolved:status='hold_unresolved'
            else:
                delta=active-allow;status='over' if delta>0 else ('under' if delta<0 else 'exact')
        out.append({'workspace':k[0],'plan':k[1],'allowance':allow,'known_active':active,'unresolved':unresolved,'active_minus_allowance':delta,'status':status})
    return {'plans':out,'seats':detail,**summary([r['status'] for r in out],{'under','exact'})}

if __name__ == "__main__": main()
