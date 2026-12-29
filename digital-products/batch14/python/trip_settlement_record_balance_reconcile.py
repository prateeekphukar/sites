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

TITLE = 'Trip Settlement Record Balance Reconcile'
INPUTS = ['opening', 'transfers']

def run(opening,transfers,now):
    oo=rows(opening,"participant currency opening_minor approved snapshot_at evidence")
    tt=rows(transfers,"transfer_id payer payee currency minor at evidence")
    refs=duplicates(oo+tt,lambda r:r['evidence']); ids=duplicates(oo,lambda r:r['participant']); tids=duplicates(tt,lambda r:r['transfer_id'])
    net={};valid=bool(oo);currencies=set();dates=set()
    for r in oo:
        try:
            require(r['participant'],r['evidence'])
            if r['participant'] in ids or r['evidence'] in refs or r['approved']!='yes' or not re.fullmatch('[A-Z]{3}',r['currency']): raise ValueError()
            d=stamp(r['snapshot_at'])
            if d>now: raise ValueError()
            dates.add(d);currencies.add(r['currency'])
            v=r['opening_minor']
            n=-number(v[1:]) if v.startswith('-') else number(v)
            net[r['participant']]=n
        except (ValueError,OverflowError):valid=False
    valid=valid and len(currencies)==len(dates)==1 and sum(net.values())==0
    out=[]
    for r in tt:
        status='hold_opening' if not valid else 'hold_invalid'
        if valid:
            try:
                require(r['transfer_id'],r['evidence'])
                if r['transfer_id'] in tids or r['evidence'] in refs or r['payer']==r['payee'] or r['payer'] not in net or r['payee'] not in net or r['currency'] not in currencies or not next(iter(dates))<stamp(r['at'])<=now: raise ValueError()
                n=number(r['minor'],1);net[r['payer']]+=n;net[r['payee']]-=n;status='recorded'
            except (ValueError,OverflowError):pass
        out.append({'transfer_id':r['transfer_id'],'status':status})
    return {'opening_valid':valid,'currency':next(iter(currencies)) if valid else None,'balances':net if valid else {},'conserved':sum(net.values())==0 if valid else None,'transfers':out,**summary([r['status'] for r in out],{'recorded'})}

if __name__ == "__main__": main()
