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

TITLE = 'Household Part Reference Evidence Match'
INPUTS = ['allowed', 'proposals']

def run(allowed,proposals,now):
    rr=rows(allowed,"item model reference_version part rule_id snapshot_at evidence")
    pp=rows(proposals,"proposal_id item model reference_version part proposed_at evidence")
    key=lambda r:(r['item'],r['model'],r['reference_version'],r['part'])
    rg=group(rr,key);pg=group(pp,lambda r:r['proposal_id'])
    refs=duplicates(rr+pp,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['rule_id'])
    held=[];valid=set()
    for k,g in sorted(rg.items()):
        try:
            require(*k)
            if len(g)!=1:raise ValueError()
            q=g[0];require(q['rule_id'],q['evidence'])
            if q['rule_id'] in rids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            valid.add(k)
        except (ValueError,OverflowError):held.append(list(k))
    out=[]
    for k,g in sorted(pg.items()):
        status='hold_invalid'
        try:
            require(k)
            if len(g)!=1:status='hold_duplicate_proposal'
            else:
                r=g[0];require(*key(r),r['evidence'])
                if r['evidence'] in refs or stamp(r['proposed_at'])>now:raise ValueError()
                status='reference_match' if key(r) in valid else ('hold_reference' if key(r) in rg else 'not_listed')
        except (ValueError,OverflowError):pass
        out.append({'proposal_id':k,'status':status})
    return {'proposals':out,'held_reference_keys':held,**summary([r['status'] for r in out]+['hold_reference_definition']*len(held),{'reference_match'})}

if __name__ == "__main__": main()
