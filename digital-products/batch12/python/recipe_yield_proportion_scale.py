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

TITLE = 'Recipe comparable-yield proportion scaling'
INPUTS = ['recipes', 'ingredients']

def run(recipes,ingredients,now):
    rr=rows(recipes,"recipe_id version base_yield base_unit base_basis target_yield target_unit target_basis snapshot_at evidence_ref")
    ii=rows(ingredients,"recipe_id version ingredient_id quantity unit evidence_ref")
    rg=group(rr,lambda r:r['recipe_id']); ig=group(ii,lambda r:r['recipe_id'])
    refs=duplicates(rr+ii,lambda r:r['evidence_ref']); out={}
    for rid in sorted(set(rg)|set(ig)):
        r,i=rg[rid],ig[rid]; status='hold_invalid'; factor=None; scaled=[]
        try:
            require(rid)
            if len(r)!=1 or not i: raise ValueError()
            q=r[0];require(q['version'],q['base_unit'],q['base_basis'],q['target_unit'],q['target_basis'],q['evidence_ref'])
            if q['evidence_ref'] in refs or stamp(q['snapshot_at'])!=now: raise ValueError()
            if (q['base_unit'],q['base_basis'])!=(q['target_unit'],q['target_basis']): status='hold_incomparable_yield'
            else:
                base=quantity(q['base_yield'],True); target=quantity(q['target_yield'],True)
                factor=target/base; seen=set(); result=[]
                for x in i:
                    require(x['ingredient_id'],x['unit'],x['evidence_ref'])
                    if x['version']!=q['version'] or x['ingredient_id'] in seen or x['evidence_ref'] in refs: raise ValueError()
                    seen.add(x['ingredient_id']); n=quantity(x['quantity'])
                    result.append({'ingredient_id':x['ingredient_id'],'unit':x['unit'],'base_quantity':fmt(n),'scaled_quantity':fmt(n*factor)})
                scaled=sorted(result,key=lambda x:x['ingredient_id']);status='scaled_on_paper'
        except ValueError: factor=None
        out[rid]={'status':status,'scale_factor':fmt(factor) if factor is not None and status=='scaled_on_paper' else None,'ingredients':scaled}
    return {'recipes':out,**summary([x['status'] for x in out.values()],{'scaled_on_paper'})}

if __name__ == "__main__": main()
