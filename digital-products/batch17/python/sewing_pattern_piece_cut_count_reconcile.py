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

TITLE = 'Sewing Pattern Piece Cut Count Reconcile'
INPUTS = ['required', 'counts']

def run(required,counts,now):
    aa=rows(required,"pattern version view piece required_count requirement_admin snapshot_at evidence")
    cc=rows(counts,"pattern version view piece observed_count observation_id observed_at evidence")
    key=lambda r:(r['pattern'],r['view'],r['piece'])
    scope=lambda r:(r['pattern'],r['view'])
    versions={k:{r['version'] for r in g} for k,g in group(aa,scope).items()}
    ag=group(aa,key);cg=group(cc,key);refs=duplicates(aa+cc,lambda r:r['evidence'])
    aids=duplicates(aa,lambda r:r['requirement_admin']);cids=duplicates(cc,lambda r:r['observation_id'])
    den=matched=0;uncertain=False;out=[]
    for k in sorted(set(ag)|set(cg)):
        a,c=ag[k],cg[k];want=observed=difference=None;status='hold_invalid'
        if a:
            if all(k):den+=1
            else:uncertain=True
        try:
            require(*k)
            if len(a)!=1 or len(c)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=a[0];want=number(q['required_count'])
                require(q['version'],q['requirement_admin'],q['evidence'])
                if q['requirement_admin'] in aids or q['evidence'] in refs or len(versions[k[:2]])!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                if not c:status='missing_record'
                else:
                    x=c[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in cids or x['evidence'] in refs or x['version']!=q['version'] or stamp(x['observed_at'])>now:raise ValueError()
                    observed=number(x['observed_count']);difference=observed-want
                    status='matched' if difference==0 else 'hold_count_mismatch'
                    if difference==0:matched+=1
        except (ValueError,OverflowError):pass
        out.append({'pattern':k[0],'view':k[1],'piece':k[2],'required_count':want,'observed_count':observed,'difference':difference,'status':status})
    return {'pieces':out,'required_keys':den,'matched_keys':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or den==0 else []),{'matched'})}

if __name__ == "__main__": main()
