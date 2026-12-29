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

TITLE = 'Book Series Volume Ownership Coverage'
INPUTS = ['volumes', 'copies']

def run(volumes,copies,now):
    vv=rows(volumes,"series version volume edition required snapshot_at evidence")
    cc=rows(copies,"copy_id series version volume edition state at evidence")
    key=lambda r:(r['series'],r['volume'])
    vg=group(vv,key);cg=group(cc,key)
    series_versions={k:{r['version'] for r in g} for k,g in group(vv,lambda r:r['series']).items()}
    ids=duplicates(cc,lambda r:r['copy_id']);refs=duplicates(vv+cc,lambda r:r['evidence'])
    out=[];den=covered=0;uncertain=False
    for k in sorted(set(vg)|set(cg)):
        v,c=vg[k],cg[k];status='hold_invalid';req=None
        if v:
            flags={r['required'] for r in v}
            if flags=={'yes'}:req=True;den+=1
            elif flags=={'no'}:req=False
            else:uncertain=True
        try:
            require(*k)
            if len(v)!=1:status='hold_missing_or_duplicate_volume'
            else:
                q=v[0];require(q['version'],q['edition'],q['evidence'])
                if q['evidence'] in refs or stamp(q['snapshot_at'])!=now or req is None or len(series_versions[k[0]])!=1:raise ValueError()
                owned=False
                for r in c:
                    require(r['copy_id'],r['evidence'])
                    if r['copy_id'] in ids or r['evidence'] in refs or r['version']!=q['version'] or r['edition']!=q['edition'] or r['state'] not in {'owned','wishlist','borrowed'} or stamp(r['at'])>now:raise ValueError()
                    owned |= r['state']=='owned'
                status='owned' if owned else ('missing_required' if req else 'optional_not_owned')
                if owned and req:covered+=1
        except (ValueError,OverflowError):pass
        out.append({'series':k[0],'volume':k[1],'required':req,'status':status})
    return {'volumes':out,'required':den,'covered':covered,'coverage':fmt(Decimal(covered)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if not den or uncertain else []),{'owned','optional_not_owned'})}

if __name__ == "__main__": main()
