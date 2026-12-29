"""Peedeefff original, standalone offline evidence review; no side effects."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation

def rows(path, fields):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames) or not set(fields.split()) <= set(reader.fieldnames):
            raise ValueError("missing or duplicate headers")
        data = list(reader)
        if any(None in r or any(v is None for v in r.values()) for r in data):
            raise ValueError("malformed CSV row")
        return [{k:v.strip() for k,v in r.items()} for r in data]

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

TITLE = 'Report source freshness cutoff gate'
INPUTS = ['sources', 'refreshes']

def run(sources,refreshes,now):
    ss=rows(sources,"source_id required max_age_minutes")
    rr=rows(refreshes,"refresh_id source_id finished_at outcome evidence_ref")
    sg=group(ss,lambda r:r['source_id']); rg=group(rr,lambda r:r['source_id'])
    dup=duplicates(rr,lambda r:r['refresh_id']); refs=duplicates(rr,lambda r:r['evidence_ref'])
    outcomes={}; required_statuses=[]; unresolved=False
    for source in sorted(set(sg)|set(rg)):
        expected=sg[source]; observed=rg[source]
        result={'required':None,'age_seconds':None,'status':'hold_invalid'}
        try:
            require(source)
            if len(expected)!=1: raise ValueError()
            s=expected[0]
            if s['required'] not in {'yes','no'}: raise ValueError()
            required=s['required']=='yes'; result['required']=required
            max_age=number(s['max_age_minutes'],0,1000000)*60
            if not observed: result['status']='missing_refresh'
            else:
                times=[]
                for r in observed:
                    require(r['refresh_id'],r['evidence_ref'])
                    if r['refresh_id'] in dup or r['evidence_ref'] in refs or r['outcome'] not in {'success','failed'}: raise ValueError()
                    t=stamp(r['finished_at'])
                    if t>now: raise ValueError()
                    times.append((t,r))
                if len({t for t,r in times})!=len(times): raise ValueError()
                latest=max(times,key=lambda p:p[0]); time,r=latest
                if r['outcome']!='success': result['status']='latest_failed'
                else:
                    age=(now-time).total_seconds()
                    result.update(age_seconds=age,status='fresh' if age<=max_age else 'stale')
        except ValueError: pass
        if result['required'] is True: required_statuses.append(result['status'])
        if result['required'] is None: unresolved=True
        outcomes[source]=result
    return {'sources':outcomes,'required_fresh':sum(s=='fresh' for s in required_statuses),'required_count':len(required_statuses),'required_gate_pass':bool(required_statuses) and all(s=='fresh' for s in required_statuses) and not unresolved}

if __name__ == "__main__": main()
