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

TITLE = 'Workshop paper-craft kit component completeness'
INPUTS = ['kits', 'bom', 'packed']

COMPONENTS={'paper_sheet','card_blank','paper_envelope','paper_sticker','paper_label'}
def run(kits,bom,packed,now):
    k=rows(kits,"kit_id project_id version snapshot_at evidence_ref")
    b=rows(bom,"project_id version component_id unit required_qty evidence_ref")
    p=rows(packed,"pack_id kit_id version component_id unit packed_qty recorded_at evidence_ref")
    kg=group(k,lambda r:r['kit_id']); bg=group(b,lambda r:(r['project_id'],r['version'])); pg=group(p,lambda r:r['kit_id'])
    pd=duplicates(p,lambda r:r['pack_id']); refs=duplicates(k+b+p,lambda r:r['evidence_ref']); out={}
    for kid in sorted(set(kg)|set(pg)):
        a,found=kg[kid],pg[kid]; status='hold_invalid'; lines=[]
        try:
            require(kid)
            if len(a)!=1: raise ValueError()
            q=a[0]; require(q['project_id'],q['version'],q['evidence_ref'])
            if q['evidence_ref'] in refs or stamp(q['snapshot_at'])!=now: raise ValueError()
            expected={}
            for x in bg[(q['project_id'],q['version'])]:
                require(x['component_id'],x['unit'],x['evidence_ref'])
                if x['component_id'] not in COMPONENTS or x['unit']!='count' or x['evidence_ref'] in refs or x['component_id'] in expected: raise ValueError()
                expected[x['component_id']]=number(x['required_qty'],1)
            if not expected: status='hold_no_required_bom'
            else:
                observed=group(found,lambda r:r['component_id'])
                for cid in sorted(set(expected)|set(observed)):
                    xs=observed[cid]; target=expected.get(cid); amount=None; stat='hold_invalid'
                    try:
                        require(cid)
                        if len(xs)>1: stat='hold_duplicate_component'
                        elif target is None: stat='unexpected_component'
                        elif not xs: stat='missing_component'
                        else:
                            x=xs[0]; require(x['pack_id'],x['evidence_ref'])
                            if x['pack_id'] in pd or x['evidence_ref'] in refs or stamp(x['recorded_at'])>now: raise ValueError()
                            if x['version']!=q['version']: stat='hold_version_mismatch'
                            elif x['unit']!='count': stat='hold_unit_mismatch'
                            else:
                                amount=number(x['packed_qty']); stat='matched' if amount==target else 'quantity_mismatch'
                    except ValueError: pass
                    lines.append({'component_id':cid,'required_qty':target,'recorded_qty':amount,'status':stat})
                status='all_recorded_components_matched' if lines and all(x['status']=='matched' for x in lines) else 'review_difference'
        except ValueError: pass
        out[kid]={'status':status,'components':lines}
    return {'kits':out,**summary([x['status'] for x in out.values()],{'all_recorded_components_matched'})}

if __name__ == "__main__": main()
