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

TITLE = 'Utility Bill Line Total Evidence Reconcile'
INPUTS = ['statements', 'expected', 'lines']

def signed(s):
    return -number(s[1:]) if s.startswith('-') else number(s)
def run(statements,expected,lines,now):
    ss=rows(statements,"statement version currency total_minor statement_admin snapshot_at evidence")
    rr=rows(expected,"statement version currency line_key category required line_admin snapshot_at evidence")
    ll=rows(lines,"statement version currency line_key category amount_minor line_id observed_at evidence")
    sg=group(ss,lambda r:r['statement']);rg=group(rr,lambda r:r['statement']);lg=group(ll,lambda r:r['statement'])
    refs=duplicates(ss+rr+ll,lambda r:r['evidence']);sids=duplicates(ss,lambda r:r['statement_admin']);aids=duplicates(rr,lambda r:r['line_admin']);lids=duplicates(ll,lambda r:r['line_id'])
    out=[]
    for k in sorted(set(sg)|set(rg)|set(lg)):
        s,r,l=sg[k],rg[k],lg[k];status='hold_statement';currency=None;total=None;observed=None;difference=None;den=verified=0;uncertain=False;complete=False
        valid_statement=False
        try:
            require(k)
            if len(s)!=1:raise ValueError()
            q=s[0];require(q['version'],q['statement_admin'],q['evidence'])
            if not re.fullmatch('[A-Z]{3}',q['currency']) or q['statement_admin'] in sids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            currency=q['currency'];total=signed(q['total_minor']);valid_statement=True
        except (ValueError,OverflowError):pass
        rkey=group(r,lambda x:x['line_key']);lkey=group(l,lambda x:x['line_key']);reports=[];subtotal=0
        for key in sorted(set(rkey)|set(lkey)):
            a,b=rkey[key],lkey[key];req=None;state='hold_invalid'
            if a:
                flags={x['required'] for x in a}
                if flags=={'yes'} and key and k:req=True;den+=1
                elif flags=={'no'} and key and k:req=False
                else:uncertain=True
            try:
                require(key)
                if not valid_statement:state='hold_statement'
                elif len(a)!=1 or len(b)>1:state='hold_missing_or_duplicate_definition'
                else:
                    y=a[0];require(y['category'],y['line_admin'],y['evidence'])
                    if y['line_admin'] in aids or y['evidence'] in refs or y['version']!=q['version'] or y['currency']!=currency or req is None or stamp(y['snapshot_at'])!=now:raise ValueError()
                    if not b:state='missing_required' if req else 'optional_not_recorded'
                    else:
                        x=b[0];require(x['line_id'],x['evidence'])
                        if x['line_id'] in lids or x['evidence'] in refs or x['version']!=q['version'] or x['currency']!=currency or x['category']!=y['category'] or stamp(x['observed_at'])>now:raise ValueError()
                        subtotal+=signed(x['amount_minor']);state='recorded'
                        if req:verified+=1
            except (ValueError,OverflowError):pass
            reports.append({'line_key':key,'required':req,'status':state})
        complete=valid_statement and den>0 and not uncertain and verified==den and all(x['status'] in {'recorded','optional_not_recorded'} for x in reports)
        if complete:
            observed=subtotal;difference=observed-total;status='aligned' if difference==0 else 'variance'
        elif valid_statement:status='hold_lines'
        out.append({'statement':k,'currency':currency,'declared_minor':total,'sum_minor':observed,'difference_minor':difference,'required':den,'verified_required':verified,'coverage':fmt(Decimal(verified)/den) if den and not uncertain else None,'lines':reports,'status':status})
    return {'statements':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
