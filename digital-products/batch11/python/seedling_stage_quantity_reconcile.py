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

TITLE = 'Seedling stage quantity reconcile'
INPUTS = ['opening', 'transfers', 'closing']

def run(opening,transfers,closing,now):
    aa=rows(opening,"cohort_id opening_stage opening_count snapshot_at evidence_ref")
    tt=rows(transfers,"transfer_id cohort_id from_stage to_stage action quantity recorded_at evidence_ref")
    zz=rows(closing,"cohort_id stage closing_count snapshot_at evidence_ref")
    ag=group(aa,lambda r:r['cohort_id']); tg=group(tt,lambda r:r['cohort_id']); zg=group(zz,lambda r:r['cohort_id'])
    td=duplicates(tt,lambda r:r['transfer_id']); refs=duplicates(aa+tt+zz,lambda r:r['evidence_ref'])
    out={}
    for cid in sorted(set(ag)|set(tg)|set(zg)):
        a,t,z=ag[cid],tg[cid],zg[cid]; status='hold_invalid'; results=[]; losses=None
        try:
            require(cid)
            if len(a)!=1: raise ValueError()
            initial=a[0]; require(initial['opening_stage'],initial['evidence_ref'])
            if initial['evidence_ref'] in refs: raise ValueError()
            at=stamp(initial['snapshot_at'])
            if at>now: raise ValueError()
            expected=defaultdict(int,{initial['opening_stage']:number(initial['opening_count'])})
            events=[]
            for x in t:
                require(x['transfer_id'],x['from_stage'],x['evidence_ref'])
                if x['transfer_id'] in td or x['evidence_ref'] in refs: raise ValueError()
                when=stamp(x['recorded_at'])
                if not at<when<=now: raise ValueError()
                if x['action']=='transfer':
                    require(x['to_stage'])
                    if x['to_stage']==x['from_stage']: raise ValueError()
                elif x['action']=='loss':
                    if x['to_stage']: raise ValueError()
                else: raise ValueError()
                events.append((when,x,number(x['quantity'],1)))
            if len({t[0] for t in events})!=len(events): raise ValueError()
            loss_count=0
            for _,x,qty in sorted(events,key=lambda r:r[0]):
                frm,to=x['from_stage'],x['to_stage']
                if expected[frm]<qty: raise ValueError()
                expected[frm]-=qty
                if x['action']=='transfer': expected[to]+=qty
                else: loss_count+=qty
            actual={}
            for q in z:
                require(q['stage'],q['evidence_ref'])
                if q['evidence_ref'] in refs or q['stage'] in actual or stamp(q['snapshot_at'])!=now: raise ValueError()
                actual[q['stage']]=number(q['closing_count'])
            losses=loss_count
            for stage in sorted(set(expected)|set(actual)):
                a_count=actual.get(stage); e_count=expected.get(stage)
                stat='unexpected_stage' if e_count is None else 'missing_stage_snapshot' if a_count is None else 'matched' if a_count==e_count else 'quantity_mismatch'
                results.append({'stage':stage,'expected_count':e_count,'observed_count':a_count,'status':stat})
            status='reconciled' if results and all(q['status']=='matched' for q in results) else 'review_difference'
        except ValueError: results=[]; losses=None
        out[cid]={'status':status,'recorded_loss_count':losses,'stages':results}
    return {'cohorts':out,**summary([x['status'] for x in out.values()],{'reconciled'})}

if __name__ == "__main__": main()
