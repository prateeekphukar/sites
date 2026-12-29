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

TITLE = 'Pottery Studio Piece Pickup Evidence'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"studio_session batch_revision piece owner_alias piece_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"studio_session batch_revision piece owner_alias pickup_state observation_id observed_at evidence")
    key=lambda r:(r['studio_session'],r['piece']);rg=group(rr,key);og=group(oo,key)
    versions={k:{r['batch_revision'] for r in g} for k,g in group(rr,lambda r:r['studio_session']).items()}
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['piece_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    den=collected=recorded=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];status='hold_invalid';state=None
        if r:
            if all(k):den+=1
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['batch_revision'],q['owner_alias'],q['piece_admin'],q['evidence'])
                if q['piece_admin'] in rids or q['evidence'] in refs or len(versions[k[0]])!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                if not o:status='missing_observation'
                else:
                    x=o[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or x['batch_revision']!=q['batch_revision'] or x['owner_alias']!=q['owner_alias']:raise ValueError()
                    if not floor<=stamp(x['observed_at'])<=now:status='hold_stale_or_future_evidence'
                    elif x['pickup_state'] not in {'collected','waiting','missing'}:status='hold_unknown_state'
                    else:
                        state=x['pickup_state'];status='recorded_'+state;recorded+=1
                        if state=='collected':collected+=1
        except (ValueError,OverflowError):pass
        out.append({'studio_session':k[0],'piece':k[1],'pickup_state':state,'status':status})
    return {'pieces':out,'required':den,'recorded':recorded,'collected':collected,'collection_coverage':fmt(Decimal(collected)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or not den else []),{'recorded_collected'})}

if __name__ == "__main__": main()
