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

TITLE = 'Newsletter Link Slot Destination Reconcile'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"issue version slot requirement target_alias purpose baseline_admin snapshot_at evidence")
    oo=rows(observations,"issue version slot state target_alias purpose observation_id observed_at evidence")
    key=lambda r:(r['issue'],r['slot']);rg=group(rr,key);og=group(oo,key)
    versions={k:{r['version'] for r in g} for k,g in group(rr,lambda r:r['issue']).items()}
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['baseline_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    den=matched=0;uncertain=False;out=[]
    # Targets are aliases, not URLs. Exact case-sensitive string after CSV-edge trim.
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];kind=None;status='hold_invalid'
        if r:
            flags={x['requirement'] for x in r}
            if len(flags)==1 and flags<= {'required','optional','no_link'} and all(k):
                kind=next(iter(flags))
                if kind=='required':den+=1
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['version'],q['baseline_admin'],q['evidence'])
                if q['baseline_admin'] in rids or q['evidence'] in refs or len(versions[k[0]])!=1 or kind is None or stamp(q['snapshot_at'])!=now:raise ValueError()
                if kind=='no_link':
                    if q['target_alias'] or q['purpose']:raise ValueError()
                else:require(q['target_alias'],q['purpose'])
                if not o:status='excluded_no_link_unobserved' if kind=='no_link' else ('missing_required' if kind=='required' else 'optional_not_recorded')
                else:
                    x=o[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or x['version']!=q['version'] or stamp(x['observed_at'])>now:raise ValueError()
                    if kind=='no_link':
                        status='recorded_no_link' if x['state']=='no_link' and not x['target_alias'] and not x['purpose'] else 'hold_unexpected_link'
                    else:
                        if x['state']!='linked':status='hold_missing_link'
                        else:
                            require(x['target_alias'],x['purpose'])
                            status='matched' if (x['target_alias'],x['purpose'])==(q['target_alias'],q['purpose']) else 'hold_destination_mismatch'
                            if status=='matched' and kind=='required':matched+=1
        except (ValueError,OverflowError):pass
        out.append({'issue':k[0],'slot':k[1],'requirement':kind,'status':status})
    return {'slots':out,'required':den,'matched':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or not den else []),{'matched','optional_not_recorded','recorded_no_link','excluded_no_link_unobserved'})}

if __name__ == "__main__": main()
