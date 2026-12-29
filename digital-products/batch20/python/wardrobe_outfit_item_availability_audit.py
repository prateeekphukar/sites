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

TITLE = 'Wardrobe Outfit Item Availability Audit'
INPUTS = ['required', 'observations']

from datetime import date
def day(s):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}",s):raise ValueError()
    return date.fromisoformat(s)
def run(required,observations,now):
    rr=rows(required,"outfit plan_date plan_revision item asset_revision category required baseline_admin snapshot_at evidence")
    oo=rows(observations,"outfit plan_date plan_revision item asset_revision state availability_date observation_id observed_at evidence")
    key=lambda r:(r['outfit'],r['plan_date'],r['item']);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['baseline_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    versions={k:{r['plan_revision'] for r in g} for k,g in group(rr,lambda r:(r['outfit'],r['plan_date'])).items()}
    asset_versions={k:{r['asset_revision'] for r in g} for k,g in group(rr,lambda r:(r['item'],r['plan_date'])).items()}
    stated={k:{(r['asset_revision'],r['state']) for r in g} for k,g in group(oo,lambda r:(r['item'],r['availability_date'])).items()}
    den=available=recorded=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];req=None;status='hold_invalid';state=None;category=None
        if r:
            flags={x['required'] for x in r}
            if flags=={'yes'} and all(k):req=True;den+=1
            elif flags=={'no'} and all(k):req=False
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['plan_revision'],q['asset_revision'],q['category'],q['baseline_admin'],q['evidence'])
                if q['baseline_admin'] in rids or q['evidence'] in refs or req is None or len(versions[k[:2]])!=1 or len(asset_versions[(k[2],k[1])])!=1 or stamp(q['snapshot_at'])!=now or day(k[1])>now.date():raise ValueError()
                category=q['category']
                if not o:status='missing_required' if req else 'optional_not_recorded'
                else:
                    x=o[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or x['plan_revision']!=q['plan_revision'] or x['asset_revision']!=q['asset_revision'] or stamp(x['observed_at'])>now:raise ValueError()
                    if day(x['availability_date'])!=day(k[1]):status='hold_stale_or_wrong_date'
                    elif x['state'] not in {'available','laundry','repair','unavailable'}:status='hold_unknown_state'
                    elif len(stated[(k[2],k[1])])!=1:status='hold_conflicting_item_state'
                    else:
                        state=x['state'];status='recorded_'+state
                        if req:
                            recorded+=1
                            if state=='available':available+=1
        except (ValueError,OverflowError):pass
        out.append({'outfit':k[0],'plan_date':k[1],'item':k[2],'category':category,'required':req,'recorded_state':state,'status':status})
    return {'items':out,'required':den,'recorded':recorded,'available':available,'availability_coverage':fmt(Decimal(available)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or not den else []),{'recorded_available','optional_not_recorded'})}

if __name__ == "__main__": main()
