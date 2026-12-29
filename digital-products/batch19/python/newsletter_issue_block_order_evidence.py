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

TITLE = 'Newsletter Issue Block Order Evidence'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"issue version block role ordinal requirement baseline_admin snapshot_at evidence")
    oo=rows(observations,"issue version block role ordinal observation_id observed_at evidence")
    key=lambda r:(r['issue'],r['block']);rg=group(rr,key);og=group(oo,key)
    versions={k:{r['version'] for r in g} for k,g in group(rr,lambda r:r['issue']).items()}
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['baseline_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    # Normalize explicitly valid integer positions for uniqueness; zero/blank are not valid ordinals.
    def position_key(r):
        try:return (r['issue'],number(r['ordinal'],1))
        except ValueError:return (r['issue'],None)
    ro=duplicates([r for r in rr if r['requirement']!='excluded'],position_key);ob=duplicates(oo,position_key)
    den=matched=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];kind=None;status='hold_invalid'
        if r:
            flags={x['requirement'] for x in r}
            if len(flags)==1 and flags<= {'required','optional','excluded'} and all(k):
                kind=next(iter(flags))
                if kind=='required':den+=1
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['version'],q['role'],q['baseline_admin'],q['evidence'])
                if q['baseline_admin'] in rids or q['evidence'] in refs or len(versions[k[0]])!=1 or kind is None or stamp(q['snapshot_at'])!=now:raise ValueError()
                if kind=='excluded':
                    if q['ordinal']!='':raise ValueError()
                    status='hold_excluded_observed' if o else 'excluded_not_observed'
                else:
                    pos=number(q['ordinal'],1)
                    if position_key(q) in ro:status='hold_duplicate_expected_ordinal'
                    elif not o:status='missing_required' if kind=='required' else 'optional_not_recorded'
                    else:
                        x=o[0];require(x['observation_id'],x['evidence'])
                        if x['observation_id'] in oids or x['evidence'] in refs or x['version']!=q['version'] or stamp(x['observed_at'])>now:raise ValueError()
                        actual=number(x['ordinal'],1)
                        if position_key(x) in ob:status='hold_duplicate_observed_ordinal'
                        elif x['role']!=q['role'] or actual!=pos:status='hold_metadata_mismatch'
                        else:
                            status='matched'
                            if kind=='required':matched+=1
        except (ValueError,OverflowError):pass
        out.append({'issue':k[0],'block':k[1],'requirement':kind,'status':status})
    return {'blocks':out,'required':den,'matched':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or not den else []),{'matched','optional_not_recorded','excluded_not_observed'})}

if __name__ == "__main__": main()
