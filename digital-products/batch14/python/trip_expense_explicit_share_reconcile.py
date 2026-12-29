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

TITLE = 'Trip Expense Explicit Share Reconcile'
INPUTS = ['expenses', 'shares']

def run(expenses,shares,now):
    ee=rows(expenses,"expense_id version payer currency paid_minor participants at evidence")
    ss=rows(shares,"expense_id version participant currency share_minor at evidence")
    eg=group(ee,lambda r:r['expense_id']);sg=group(ss,lambda r:r['expense_id'])
    refs=duplicates(ee+ss,lambda r:r['evidence'])
    out=[];net=defaultdict(int)
    for k in sorted(set(eg)|set(sg)):
        e,s=eg[k],sg[k]; status='hold_invalid'
        try:
            require(k)
            if len(e)!=1: status='hold_missing_or_duplicate_expense'
            elif not s: status='hold_missing_shares'
            else:
                q=e[0]; require(q['version'],q['payer'],q['evidence'])
                if not re.fullmatch('[A-Z]{3}',q['currency']) or q['evidence'] in refs or stamp(q['at'])>now: raise ValueError()
                paid=number(q['paid_minor'],1); amounts={}
                participants=[x.strip() for x in q['participants'].split(';')]
                if not all(participants) or len(set(participants))!=len(participants) or q['payer'] not in participants:raise ValueError()
                for r in s:
                    require(r['participant'],r['evidence'])
                    if r['participant'] in amounts or r['evidence'] in refs or r['version']!=q['version'] or r['currency']!=q['currency'] or stamp(r['at'])>now: raise ValueError()
                    amounts[r['participant']]=number(r['share_minor'])
                if set(amounts)!=set(participants):status='hold_participant_coverage'
                elif sum(amounts.values())!=paid: status='hold_share_sum'
                else:
                    status='aligned';net[(q['currency'],q['payer'])]+=paid
                    for who,n in amounts.items():net[(q['currency'],who)]-=n
        except (ValueError,OverflowError): pass
        out.append({'expense_id':k,'status':status})
    return {'expenses':out,'recorded_net':[{'currency':c,'participant':w,'minor':n} for (c,w),n in sorted(net.items())],**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
