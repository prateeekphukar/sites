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

TITLE = 'Peer Review Pair Allocation Coverage'
INPUTS = ['roster', 'pairs']

def run(roster,pairs,now):
    rr=rows(roster,"project round revision person group eligible required_in required_out exclude_same_group roster_id snapshot_at evidence")
    pp=rows(pairs,"project round revision reviewer author pair_id at evidence")
    scope=lambda r:(r['project'],r['round'])
    rg=group(rr,lambda r:(*scope(r),r['person']))
    versions={k:{r['revision'] for r in g} for k,g in group(rr,scope).items()}
    policies={k:{r['exclude_same_group'] for r in g} for k,g in group(rr,scope).items()}
    refs=duplicates(rr+pp,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['roster_id']);pids=duplicates(pp,lambda r:r['pair_id'])
    valid={};requirements={};out=[]
    for k,g in sorted(rg.items()):
        try:
            require(*k)
            if len(g)!=1:raise ValueError()
            r=g[0];require(r['revision'],r['group'],r['evidence'])
            if r['eligible'] not in {'yes','no'} or r['exclude_same_group'] not in {'yes','no'}:raise ValueError()
            qi,qo=number(r['required_in']),number(r['required_out'])
            if r['eligible']=='yes':requirements[k]=(qi,qo)
            elif qi or qo:raise ValueError()
            require(r['roster_id'])
            if r['roster_id'] in rids or r['evidence'] in refs or len(versions[k[:2]])!=1 or len(policies[k[:2]])!=1 or stamp(r['snapshot_at'])!=now:raise ValueError()
            valid[k]=r
        except (ValueError,OverflowError):pass
    pair_report=[];incoming=Counter();outgoing=Counter()
    for k,g in sorted(group(pp,lambda r:(*scope(r),r['reviewer'],r['author'])).items()):
        status='hold_invalid'
        try:
            require(*k)
            if len(g)!=1:status='hold_duplicate_pair'
            elif k[2]==k[3]:status='hold_self'
            else:
                r=g[0];require(r['revision'],r['pair_id'],r['evidence'])
                if r['pair_id'] in pids or r['evidence'] in refs or stamp(r['at'])>now:raise ValueError()
                a,b=valid.get((*k[:2],k[2])),valid.get((*k[:2],k[3]))
                if not a or not b or a['eligible']!='yes' or b['eligible']!='yes' or a['revision']!=r['revision'] or b['revision']!=r['revision']:status='hold_roster_or_revision'
                elif a['exclude_same_group']=='yes' and a['group']==b['group']:status='hold_group'
                else:
                    status='valid';outgoing[(*k[:2],k[2])]+=1;incoming[(*k[:2],k[3])]+=1
        except (ValueError,OverflowError):pass
        pair_report.append({'project':k[0],'round':k[1],'reviewer':k[2],'author':k[3],'status':status})
    den_i=den_o=met_i=met_o=0;uncertain=False
    for k in sorted(rg):
        req=requirements.get(k);i=incoming[k];o=outgoing[k]
        state='hold_roster'
        if req is None:
            if k in valid and valid[k]['eligible']=='no':state='ineligible'
            else:uncertain=True
        else:
            qi,qo=req;den_i+=qi;den_o+=qo
            if k in valid:
                met_i+=min(qi,i);met_o+=min(qo,o);state='exact' if (i,o)==req else 'quota_variance'
        out.append({'project':k[0],'round':k[1],'person':k[2],'required_in':req[0] if req else None,'required_out':req[1] if req else None,'valid_in':i,'valid_out':o,'status':state})
    return {'pairs':pair_report,'people':out,'required_in':den_i,'required_out':den_o,'covered_in':met_i,'covered_out':met_o,'coverage_in':fmt(Decimal(met_i)/den_i) if den_i and not uncertain else None,'coverage_out':fmt(Decimal(met_o)/den_o) if den_o and not uncertain else None,**summary([r['status'] for r in pair_report+out]+(['hold_denominator'] if uncertain or not den_i or not den_o else []),{'valid','exact','ineligible'})}

if __name__ == "__main__": main()
