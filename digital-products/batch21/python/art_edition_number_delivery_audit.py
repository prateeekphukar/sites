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

TITLE = 'Art Edition Number Delivery Audit'
INPUTS = ['editions', 'required', 'observations']

def nkey(r):
    # Normalize digit strings to numeric logical identity; invalid raw keys remain visibly separate.
    try:return (0,number(r['number_key'],1))
    except ValueError:return (1,r['number_key'])
def run(editions,required,observations,now):
    ee=rows(editions,"edition revision edition_size edition_admin evidence_from snapshot_at evidence")
    rr=rows(required,"edition revision number_key intended_state number_admin snapshot_at evidence")
    oo=rows(observations,"edition revision number_key observed_state issue_id observed_at evidence")
    key=lambda r:r['edition'];eg=group(ee,key);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(ee+rr+oo,lambda r:r['evidence']);eids=duplicates(ee,lambda r:r['edition_admin']);rids=duplicates(rr,lambda r:r['number_admin']);oids=duplicates(oo,lambda r:r['issue_id'])
    out=[]
    for k in sorted(set(eg)|set(rg)|set(og)):
        e,r,o=eg[k],rg[k],og[k];valid=False;size=None;den=matched=0;uncertain=False;items=[]
        try:
            require(k)
            if len(e)!=1:raise ValueError()
            q=e[0];require(q['revision'],q['edition_admin'],q['evidence'])
            if q['edition_admin'] in eids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            size=number(q['edition_size'],1);valid=True
        except (ValueError,OverflowError):pass
        a=group(r,nkey);b=group(o,nkey)
        for nk in sorted(set(a)|set(b)):
            x,y=a[nk],b[nk];status='hold_invalid';recorded=None
            if x:
                if k and nk[0]==0:den+=1
                else:uncertain=True
            try:
                if nk[0]!=0:status='hold_invalid_number'
                elif not valid:status='hold_edition'
                elif nk[1]>size:status='hold_out_of_range'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['number_admin'],z['evidence'])
                    if z['number_admin'] in rids or z['evidence'] in refs or z['revision']!=q['revision'] or z['intended_state'] not in {'reserved','delivered'} or stamp(z['snapshot_at'])!=now:raise ValueError()
                    if not y:status='missing_issue_evidence'
                    else:
                        v=y[0];require(v['issue_id'],v['evidence'])
                        if v['issue_id'] in oids or v['evidence'] in refs or v['revision']!=q['revision'] or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        if v['observed_state'] not in {'reserved','delivered','void'}:raise ValueError()
                        recorded=v['observed_state'];status='matched' if recorded==z['intended_state'] else 'hold_state_mismatch'
                        if status=='matched':matched+=1
            except (ValueError,OverflowError):pass
            items.append({'number_key':nk[1],'observed_state':recorded,'status':status})
        complete=valid and den>0 and not uncertain and den==matched and all(x['status']=='matched' for x in items)
        out.append({'edition':k,'edition_size':size,'required_keys':den,'matched':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,'numbers':items,'status':'aligned' if complete else 'hold_incomplete'})
    return {'editions':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
