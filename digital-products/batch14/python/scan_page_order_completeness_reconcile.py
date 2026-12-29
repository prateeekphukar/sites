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

TITLE = 'Scan Page Order Completeness Reconcile'
INPUTS = ['documents', 'pages']

def run(documents,pages,now):
    dd=rows(documents,"document revision expected_pages snapshot_at evidence")
    pp=rows(pages,"document revision source_ordinal exported_position captured_at evidence")
    dg=group(dd,lambda r:r['document']);pg=group(pp,lambda r:r['document'])
    refs=duplicates(dd+pp,lambda r:r['evidence']);out=[]
    for k in sorted(set(dg)|set(pg)):
        d,p=dg[k],pg[k];status='hold_invalid';missing=[];extra=[];out_of_order=[]
        try:
            require(k)
            if len(d)!=1:status='hold_missing_or_duplicate_document'
            else:
                q=d[0];require(q['revision'],q['evidence'])
                if q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
                n=number(q['expected_pages'],1,100000)
                seen=set();pos=set()
                for r in p:
                    require(r['evidence'])
                    if r['evidence'] in refs or r['revision']!=q['revision'] or stamp(r['captured_at'])>now:raise ValueError()
                    s=number(r['source_ordinal'],1);e=number(r['exported_position'],1)
                    if s in seen or e in pos:raise ValueError()
                    seen.add(s);pos.add(e)
                    if s!=e:out_of_order.append(s)
                missing=sorted(set(range(1,n+1))-seen);extra=sorted(seen-set(range(1,n+1)))
                status='aligned' if not missing and not extra and not out_of_order and pos==set(range(1,n+1)) else 'hold_page_set_or_order'
        except (ValueError,OverflowError):pass
        out.append({'document':k,'status':status,'missing_source':missing,'extra_source':extra,'misordered_source':sorted(out_of_order)})
    return {'documents':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
