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

TITLE = 'Catalog Channel Price Snapshot Reconcile'
INPUTS = ['expected', 'observations']

def run(expected,observations,now):
    ee=rows(expected,"product variant channel market price_type revision currency basis expected_minor expectation_admin snapshot_at evidence")
    oo=rows(observations,"product variant channel market price_type revision currency basis observed_minor observation_id snapshot_at evidence")
    key=lambda r:(r['product'],r['variant'],r['channel'],r['market'],r['price_type'])
    eg=group(ee,key);og=group(oo,key);refs=duplicates(ee+oo,lambda r:r['evidence'])
    eids=duplicates(ee,lambda r:r['expectation_admin']);oids=duplicates(oo,lambda r:r['observation_id']);versions={k:{r['revision'] for r in g} for k,g in group(ee,lambda r:(r['product'],r['variant'])).items()}
    den=compared=matched=0;uncertain=False;out=[]
    for k in sorted(set(eg)|set(og)):
        e,o=eg[k],og[k];status='hold_invalid';currency=None;expected_value=observed_value=diff=None
        if e:
            if all(k):den+=1
            else:uncertain=True
        try:
            require(*k)
            if len(e)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=e[0];require(q['revision'],q['expectation_admin'],q['basis'],q['evidence'])
                if q['expectation_admin'] in eids or q['evidence'] in refs or k[4] not in {'base','sale'} or len(versions[k[:2]])!=1 or not re.fullmatch('[A-Z]{3}',q['currency']) or stamp(q['snapshot_at'])!=now:raise ValueError()
                currency=q['currency'];expected_value=number(q['expected_minor'])
                if not o:status='missing_snapshot'
                else:
                    x=o[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or any(x[f]!=q[f] for f in ['revision','currency','basis']):status='hold_key_or_basis_conflict'
                    elif stamp(x['snapshot_at'])!=now:status='hold_stale_or_future_snapshot'
                    else:
                        observed_value=number(x['observed_minor']);diff=observed_value-expected_value;compared+=1
                        status='matched' if diff==0 else 'variance'
                        if diff==0:matched+=1
        except (ValueError,OverflowError):pass
        out.append({'product':k[0],'variant':k[1],'channel':k[2],'market':k[3],'price_type':k[4],'currency':currency,'expected_minor':expected_value,'observed_minor':observed_value,'difference_minor':diff,'status':status})
    return {'snapshots':out,'required':den,'compared':compared,'matched':matched,'coverage':fmt(Decimal(compared)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or not den else []),{'matched'})}

if __name__ == "__main__": main()
