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

TITLE = 'Photo selected export variant reconciliation'
INPUTS = ['sources', 'requirements', 'observed']

def run(sources,requirements,observed,now):
    ss=rows(sources,"asset_id approved_version state approved_at evidence_ref")
    rr=rows(requirements,"asset_id version rendition_key format pixel_width pixel_height evidence_ref")
    oo=rows(observed,"export_id asset_id version rendition_key format pixel_width pixel_height recorded_at evidence_ref")
    sg=group(ss,lambda r:r['asset_id']); key=lambda r:(r['asset_id'],r['rendition_key']);rg=group(rr,key);og=group(oo,key)
    ids=duplicates(oo,lambda r:r['export_id']);refs=duplicates(ss+rr+oo,lambda r:r['evidence_ref']);out=[]
    for k in sorted(set(rg)|set(og)):
        s,r,o=sg.get(k[0],[]),rg[k],og[k];status='hold_invalid'
        try:
            require(*k)
            if len(s)!=1 or len(r)>1 or len(o)>1: status='hold_duplicate_or_missing_master'
            elif not r: status='unexpected_export'
            else:
                master,q=s[0],r[0]
                require(master['approved_version'],master['evidence_ref'],q['format'],q['evidence_ref'])
                ts=stamp(master['approved_at'])
                if master['state']!='approved' or ts>now or master['evidence_ref'] in refs or q['evidence_ref'] in refs: raise ValueError()
                w,h=number(q['pixel_width'],1),number(q['pixel_height'],1)
                if q['version']!=master['approved_version']: status='hold_requirement_version'
                elif not o: status='missing_export'
                else:
                    x=o[0];require(x['export_id'],x['evidence_ref'],x['format'])
                    if x['export_id'] in ids or x['evidence_ref'] in refs or not ts<=stamp(x['recorded_at'])<=now: raise ValueError()
                    if x['version']!=q['version']: status='hold_stale_version'
                    elif x['format']!=q['format']: status='format_mismatch'
                    elif (number(x['pixel_width'],1),number(x['pixel_height'],1))!=(w,h): status='dimension_mismatch'
                    else: status='recorded_metadata_matched'
        except ValueError: pass
        out.append({'asset_id':k[0],'rendition_key':k[1],'status':status})
    missing=sorted(set(sg)-{k[0] for k in rg if rg[k]})
    result=summary([x['status'] for x in out],{'recorded_metadata_matched'});result['all_aligned'] &= not missing
    return {'renditions':out,'assets_without_rendition_requirements':missing,**result}

if __name__ == "__main__": main()
