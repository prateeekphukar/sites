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

TITLE = 'Seed batch emergence observation'
INPUTS = ['batches', 'observations']

def run(batches,observations,now):
    bb=rows(batches,"batch_id cultivar sown_count sown_at evidence_ref")
    oo=rows(observations,"observation_id batch_id observed_at cumulative_emerged evidence_ref")
    bg=group(bb,lambda r:r['batch_id']); og=group(oo,lambda r:r['batch_id'])
    od=duplicates(oo,lambda r:r['observation_id']); refs=duplicates(bb+oo,lambda r:r['evidence_ref'])
    out={}
    for bid in sorted(set(bg)|set(og)):
        b,o=bg[bid],og[bid]; status='hold_invalid'; denominator=None; count=None; fraction=None; future=0
        try:
            require(bid)
            if len(b)!=1: raise ValueError()
            a=b[0]; require(a['cultivar'],a['evidence_ref'])
            if a['evidence_ref'] in refs: raise ValueError()
            sow=stamp(a['sown_at'])
            if sow>now: raise ValueError()
            # Unknown sown quantity is not zero; valid observed counts may still be recorded.
            denominator=number(a['sown_count']) if a['sown_count'] else None
            history=[]
            for x in o:
                require(x['observation_id'],x['evidence_ref'])
                if x['observation_id'] in od or x['evidence_ref'] in refs: raise ValueError()
                t=stamp(x['observed_at'])
                if t<sow: raise ValueError()
                if t>now: future+=1; continue
                n=number(x['cumulative_emerged'])
                if denominator is not None and n>denominator: raise ValueError()
                history.append((t,n))
            if len({t for t,_ in history})!=len(history): raise ValueError()
            history.sort()
            if any(a[1]>b[1] for a,b in zip(history,history[1:])): raise ValueError()
            if history: count=history[-1][1]
            if denominator is None: status='hold_unknown_sown_count'
            elif not history: status='not_yet_observed'
            elif denominator==0: status='zero_sown_unassessable'
            else: fraction=count/denominator; status='observed'
        except ValueError: count=None; fraction=None; status='hold_invalid'
        out[bid]={'status':status,'sown_count':denominator,'observed_emerged_count':count,'emergence_fraction':fraction,'future_observations_excluded':future}
    return {'batches':out,'counts':dict(sorted(Counter(x['status'] for x in out.values()).items()))}

if __name__ == "__main__": main()
