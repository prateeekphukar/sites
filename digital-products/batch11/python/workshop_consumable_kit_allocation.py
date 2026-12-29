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

TITLE = 'Workshop paper-craft consumable kit allocation'
INPUTS = ['plans', 'components', 'stock']

COMPONENTS={'paper_sheet','card_blank','paper_envelope','paper_sticker','paper_label'}
def run(plans,components,stock,now):
    p=rows(plans,"plan_id project_id version participant_count state snapshot_at evidence_ref")
    b=rows(components,"plan_id project_id version component_id unit per_kit_qty spare_qty scope evidence_ref")
    s=rows(stock,"component_id unit available_qty committed_qty snapshot_at evidence_ref")
    pg=group(p,lambda r:r['plan_id']); bg=group(b,lambda r:r['plan_id']); sg=group(s,lambda r:(r['component_id'],r['unit']))
    refs=duplicates(p+b+s,lambda r:r['evidence_ref']); totals=defaultdict(lambda:[0,0]); invalid_plans=[]; excluded=[]; scope_unknown=False
    for pid in sorted(set(pg)|set(bg)):
        a,parts=pg[pid],bg[pid]
        try:
            require(pid)
            if len(a)!=1: raise ValueError()
            q=a[0];require(q['project_id'],q['version'],q['evidence_ref'])
            if stamp(q['snapshot_at'])!=now or q['evidence_ref'] in refs: raise ValueError()
            if q['state'] in {'cancelled','tentative'}: excluded.append(pid); continue
            if q['state']!='confirmed' or not parts: raise ValueError()
            seats=number(q['participant_count'],1,100000); keys=set(); planned=[]
            for x in parts:
                require(x['component_id'],x['unit'],x['evidence_ref'])
                if (x['project_id'],x['version'])!=(q['project_id'],q['version']): raise ValueError()
                if x['component_id'] not in COMPONENTS or x['unit']!='count' or x['evidence_ref'] in refs or (x['component_id'],x['unit']) in keys or x['scope'] not in {'required','optional'}: raise ValueError()
                keys.add((x['component_id'],x['unit']))
                per,spare=number(x['per_kit_qty'],0,100000),number(x['spare_qty'],0,1000000)
                qty=per*seats+spare
                if qty<=0 or qty>1000000000: raise ValueError()
                planned.append(((x['component_id'],x['unit']),x['scope'],qty))
            if not any(scope=='required' for _,scope,_ in planned): raise ValueError()
            for k,scope,qty in planned: totals[k][int(scope=='optional')]+=qty
        except ValueError: invalid_plans.append(pid); scope_unknown=True
    out=[]
    for k in sorted(set(totals)|set(sg)):
        required,optional=totals.get(k,[0,0]); net=None; short=None; status='hold_invalid'
        try:
            require(*k)
            if k[0] not in COMPONENTS or k[1]!='count': raise ValueError()
            if k not in totals: status='unrequested_stock'
            elif scope_unknown: status='hold_invalid_plan_scope'
            elif len(sg[k])!=1: status='hold_missing_or_duplicate_stock'
            else:
                q=sg[k][0]; require(q['evidence_ref'])
                if q['evidence_ref'] in refs or stamp(q['snapshot_at'])!=now: raise ValueError()
                avail,committed=number(q['available_qty']),number(q['committed_qty'])
                if committed>avail: raise ValueError()
                net=avail-committed; short=max(0,required+optional-net)
                status='recorded_shortage' if short else 'allocated_on_paper'
        except ValueError: pass
        out.append({'component_id':k[0],'unit':k[1],'required_qty':required if not scope_unknown else None,'optional_qty':optional if not scope_unknown else None,'net_available_qty':net,'shortage_qty':short,'status':status})
    gate=bool(totals) and not invalid_plans and all(d['status'] in {'allocated_on_paper','unrequested_stock'} for d in out)
    return {'components':out,'held_plan_ids':invalid_plans,'excluded_plan_ids':excluded,'all_allocated_on_paper':gate}

if __name__ == "__main__": main()
