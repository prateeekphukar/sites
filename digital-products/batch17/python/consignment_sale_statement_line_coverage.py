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

TITLE = 'Consignment Sale Statement Line Coverage'
INPUTS = ['statements', 'expected', 'lines']

def signed(x):return -number(x[1:]) if x.startswith('-') else number(x)
def run(statements,expected,lines,now):
    ss=rows(statements,"statement period version owner venue currency statement_admin snapshot_at evidence")
    rr=rows(expected,"statement period version sale_key item owner venue currency expected_minor required expectation_admin snapshot_at evidence")
    ll=rows(lines,"statement period version sale_key item owner venue currency amount_minor line_id recorded_at evidence")
    key=lambda r:r['statement']
    sg=group(ss,key);rg=group(rr,key);lg=group(ll,key)
    refs=duplicates(ss+rr+ll,lambda r:r['evidence']);sids=duplicates(ss,lambda r:r['statement_admin']);rids=duplicates(rr,lambda r:r['expectation_admin']);lids=duplicates(ll,lambda r:r['line_id'])
    sale_ids=duplicates(rr,lambda r:(r['owner'],r['venue'],r['period'],r['sale_key']))
    out=[]
    for k in sorted(set(sg)|set(rg)|set(lg)):
        s,r,l=sg[k],rg[k],lg[k];valid=False;currency=None;den=matched=0;uncertain=False;reports=[]
        try:
            require(k)
            if len(s)!=1:raise ValueError()
            q=s[0];require(q['period'],q['version'],q['owner'],q['venue'],q['statement_admin'],q['evidence'])
            if q['statement_admin'] in sids or q['evidence'] in refs or not re.fullmatch('[A-Z]{3}',q['currency']) or stamp(q['snapshot_at'])!=now:raise ValueError()
            valid=True;currency=q['currency']
        except (ValueError,OverflowError):pass
        akey=group(r,lambda x:x['sale_key']);bkey=group(l,lambda x:x['sale_key'])
        for sk in sorted(set(akey)|set(bkey)):
            a,b=akey[sk],bkey[sk];req=None;state='hold_invalid';difference=None
            if a:
                flags={x['required'] for x in a}
                if flags=={'yes'} and k and sk:req=True;den+=1
                elif flags=={'no'} and k and sk:req=False
                else:uncertain=True
            try:
                require(sk)
                if not valid:state='hold_statement'
                elif len(a)!=1 or len(b)>1:state='hold_missing_or_duplicate_definition'
                else:
                    y=a[0];require(y['item'],y['expectation_admin'],y['evidence'])
                    fields=['period','version','owner','venue','currency']
                    if y['expectation_admin'] in rids or y['evidence'] in refs or (y['owner'],y['venue'],y['period'],sk) in sale_ids or any(y[f]!=q[f] for f in fields) or req is None or stamp(y['snapshot_at'])!=now:raise ValueError()
                    exp=signed(y['expected_minor'])
                    if not b:state='missing_required' if req else 'optional_not_recorded'
                    else:
                        x=b[0];require(x['line_id'],x['evidence'])
                        if x['line_id'] in lids or x['evidence'] in refs or any(x[f]!=y[f] for f in fields+['item']) or stamp(x['recorded_at'])>now:raise ValueError()
                        amount=signed(x['amount_minor']);difference=amount-exp
                        state='matched' if difference==0 else 'hold_amount_mismatch'
                        if req and difference==0:matched+=1
            except (ValueError,OverflowError):pass
            reports.append({'sale_key':sk,'required':req,'difference_minor':difference,'status':state})
        complete=valid and den>0 and not uncertain and matched==den and all(x['status'] in {'matched','optional_not_recorded'} for x in reports)
        out.append({'statement':k,'currency':currency,'required':den,'matched':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,'lines':reports,'status':'aligned' if complete else 'hold_statement' if not valid else 'hold_lines'})
    return {'statements':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
