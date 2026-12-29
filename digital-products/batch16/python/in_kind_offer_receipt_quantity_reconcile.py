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

TITLE = 'In Kind Offer Receipt Quantity Reconcile'
INPUTS = ['offers', 'receipts']

def run(offers,receipts,now):
    bb=rows(offers,"offer line item version unit offered_qty approved offer_id snapshot_at evidence")
    rr=rows(receipts,"offer line item version unit received_qty status receipt_id observed_at evidence")
    key=lambda r:(r['offer'],r['line'])
    bg=group(bb,key);rg=group(rr,key);refs=duplicates(bb+rr,lambda r:r['evidence'])
    bids=duplicates(bb,lambda r:r['offer_id']);rids=duplicates(rr,lambda r:r['receipt_id'])
    out=[]
    for k in sorted(set(bg)|set(rg)):
        b,r=bg[k],rg[k];status='hold_invalid';offered=None;accepted=None;residual=None;item=unit=None;pending=0
        try:
            require(*k)
            if len(b)!=1:status='hold_missing_or_duplicate_offer'
            else:
                q=b[0];require(q['item'],q['version'],q['unit'],q['offer_id'],q['evidence'])
                item,unit=q['item'],q['unit']
                if q['offer_id'] in bids or q['evidence'] in refs or q['approved']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
                offered=number(q['offered_qty'],1)
                total=0
                for x in r:
                    require(x['receipt_id'],x['evidence'])
                    if x['receipt_id'] in rids or x['evidence'] in refs or any(x[f]!=q[f] for f in ['item','version','unit']) or stamp(x['observed_at'])>now:raise ValueError()
                    if x['status']=='pending':
                        if x['received_qty']!='':number(x['received_qty'],1)
                        pending+=1;continue
                    if x['status']!='accepted':raise ValueError()
                    total+=number(x['received_qty'],1)
                if total>offered:status='hold_overage'
                else:
                    accepted=total;residual=offered-total
                    status='pending_evidence' if pending else ('fully_recorded' if residual==0 else 'outstanding')
        except (ValueError,OverflowError):pass
        out.append({'offer':k[0],'line':k[1],'item':item,'unit':unit,'offered':offered,'accepted_recorded':accepted,'residual_recorded':residual,'pending_rows':pending,'status':status})
    return {'lines':out,**summary([r['status'] for r in out],{'fully_recorded'})}

if __name__ == "__main__": main()
