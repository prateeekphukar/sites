"""Peedeefff original, standalone offline evidence review; no side effects."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation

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

TITLE = 'Pet sitter nonmedical supply handoff evidence'
INPUTS = ['requirements', 'handoffs']

ITEMS={'waste_bags','litter_scoop','washable_bowl','towel','paper_waste_liner'}
def run(requirements,handoffs,now):
    r=rows(requirements,"pet_alias care_period item_key required_qty unit source_alias period_start period_end expectation_ref")
    h=rows(handoffs,"handoff_id pet_alias care_period item_key available_qty unit source_alias recorded_at valid_through state evidence_ref")
    key=lambda x:(x['pet_alias'],x['care_period'],x['item_key']); rg=group(r,key); hg=group(h,key)
    hd=duplicates(h,lambda x:x['handoff_id']); refs=duplicates(h,lambda x:x['evidence_ref']); reqrefs=duplicates(r,lambda x:x['expectation_ref']); out=[]
    for k in sorted(set(rg)|set(hg)):
        a,b=rg[k],hg[k]; status='hold_invalid'; need=None; available=None
        try:
            require(*k)
            if k[2] not in ITEMS: raise ValueError()
            if len(a)>1 or len(b)>1: status='hold_duplicate_occurrence'
            elif not a: status='unexpected_handoff'
            else:
                q=a[0]; require(q['unit'],q['source_alias'],q['expectation_ref'])
                if q['expectation_ref'] in reqrefs: raise ValueError()
                start,end=stamp(q['period_start']),stamp(q['period_end'])
                if not start<end or now>=end: raise ValueError()
                need=number(q['required_qty'],1)
                if not b: status='missing_handoff'
                else:
                    x=b[0]; require(x['handoff_id'],x['evidence_ref'],x['unit'],x['source_alias'])
                    if x['handoff_id'] in hd or x['evidence_ref'] in refs: raise ValueError()
                    recorded,valid=stamp(x['recorded_at']),stamp(x['valid_through'])
                    if not recorded<=now<=valid or valid<end: status='hold_expired_or_future'
                    elif x['state']!='confirmed': status='hold_uncertain'
                    elif x['unit']!=q['unit']: status='hold_unit_mismatch'
                    elif x['source_alias']!=q['source_alias']: status='hold_source_mismatch'
                    else:
                        available=number(x['available_qty'])
                        status='quantity_recorded_sufficient' if available>=need else 'recorded_shortage'
        except ValueError: available=None
        out.append({'pet_alias':k[0],'care_period':k[1],'item_key':k[2],'required_qty':need,'observed_qty':available,'status':status})
    return {'handoff_items':out,**summary([x['status'] for x in out],{'quantity_recorded_sufficient'})}

if __name__ == "__main__": main()
