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

TITLE = 'Household Service Visit Task Record Reconcile'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"visit task item version required baseline_id snapshot_at evidence")
    oo=rows(observations,"visit task item version observation_id status observed_at evidence")
    key=lambda r:(r['visit'],r['task'])
    rg=group(rr,key);og=group(oo,key);refs=duplicates(rr+oo,lambda r:r['evidence'])
    bids=duplicates(rr,lambda r:r['baseline_id']);oids=duplicates(oo,lambda r:r['observation_id'])
    den=done=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];req=None;status='hold_invalid'
        if r:
            flags={x['required'] for x in r}
            if flags=={'yes'} and all(k):req=True;den+=1
            elif flags=={'no'} and all(k):req=False
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['item'],q['version'],q['baseline_id'],q['evidence'])
                if q['baseline_id'] in bids or q['evidence'] in refs or req is None or stamp(q['snapshot_at'])!=now:raise ValueError()
                if not o:status='missing_required' if req else 'optional_not_recorded'
                else:
                    x=o[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or x['item']!=q['item'] or x['version']!=q['version'] or stamp(x['observed_at'])>now:raise ValueError()
                    if x['status']!='completed':status='hold_not_completed'
                    else:
                        status='documented_complete'
                        if req:done+=1
        except (ValueError,OverflowError):pass
        out.append({'visit':k[0],'task':k[1],'required':req,'status':status})
    return {'tasks':out,'required':den,'documented':done,'coverage':fmt(Decimal(done)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or not den else []),{'documented_complete','optional_not_recorded'})}

if __name__ == "__main__": main()
