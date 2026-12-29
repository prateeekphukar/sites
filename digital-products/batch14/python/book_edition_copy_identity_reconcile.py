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

def quantity(value, positive=False):
    # Decimal input up to six fractional digits, no float or scientific notation.
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,6})?",value): raise ValueError("decimal quantity required")
    n=Decimal(value)
    if not 0<=n<=Decimal(1000000000) or (positive and n==0): raise ValueError("quantity out of bounds")
    return n

def fmt(n):
    # Fixed six fractional digits, half-even; zero remains numeric-looking string.
    return format(n.quantize(Decimal("0.000001")), "f")

TITLE = 'Book Edition Copy Identity Reconcile'
INPUTS = ['editions', 'copies']

def isbn(v):
    n=v.replace('-','').replace(' ','').upper()
    if not n:return ''
    if not re.fullmatch(r'(?:[0-9]{13}|[0-9]{9}[0-9X])',n):raise ValueError()
    if len(n)==13 and sum(int(x)*(1 if i%2==0 else 3) for i,x in enumerate(n))%10:raise ValueError()
    if len(n)==10 and sum((10-i)*(10 if x=='X' else int(x)) for i,x in enumerate(n))%11:raise ValueError()
    return n
def run(editions,copies,now):
    ee=rows(editions,"edition_id work binding language isbn revision snapshot_at evidence")
    cc=rows(copies,"copy_id edition_id work binding language isbn revision state at evidence")
    eg=group(ee,lambda r:r['edition_id']);cg=group(cc,lambda r:r['copy_id'])
    refs=duplicates(ee+cc,lambda r:r['evidence'])
    valid={};edition_issues=[]; owned=Counter()
    for k,g in sorted(eg.items()):
        try:
            require(k)
            if len(g)!=1:raise ValueError()
            r=g[0];require(r['work'],r['binding'],r['language'],r['revision'],r['evidence'])
            if r['evidence'] in refs or stamp(r['snapshot_at'])!=now:raise ValueError()
            valid[k]=(r['work'],r['binding'],r['language'],isbn(r['isbn']),r['revision'])
        except (ValueError,OverflowError):edition_issues.append(k)
    out=[]
    for k,g in sorted(cg.items()):
        status='hold_invalid'
        try:
            require(k)
            if len(g)!=1:status='hold_duplicate_copy'
            else:
                r=g[0]; require(r['evidence'])
                if r['evidence'] in refs or stamp(r['at'])>now:raise ValueError()
                if r['edition_id'] not in valid:status='hold_unknown_edition'
                elif valid[r['edition_id']]!=(r['work'],r['binding'],r['language'],isbn(r['isbn']),r['revision']):status='hold_metadata_mismatch'
                elif r['state'] not in {'owned','wishlist','borrowed'}:status='hold_unknown_state'
                else:
                    status=r['state']
                    if status=='owned':owned[r['edition_id']]+=1
        except (ValueError,OverflowError):pass
        out.append({'copy_id':k,'status':status})
    return {'copies':out,'owned_by_edition':dict(owned),'held_editions':edition_issues,**summary([r['status'] for r in out]+['hold_edition']*len(edition_issues),{'owned','wishlist','borrowed'})}

if __name__ == "__main__": main()
