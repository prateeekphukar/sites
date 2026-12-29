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

TITLE = 'Membership roster effective status reconciliation'
INPUTS = ['roster', 'events']

def run(roster,events,now):
    rr=rows(roster,"member_id snapshot_status snapshot_at evidence_ref")
    ee=rows(events,"event_id member_id effective_at transition evidence_ref")
    rg=group(rr,lambda r:r['member_id']); eg=group(ee,lambda r:r['member_id']); dup=duplicates(ee,lambda r:r['event_id']); refs=duplicates(ee,lambda r:r['evidence_ref'])
    out={}
    for mid in sorted(set(rg)|set(eg)):
        r,e=rg[mid],eg[mid]; status='hold_invalid'; state=None; future=0
        try:
            require(mid)
            if len(r)!=1: raise ValueError()
            snapshot=r[0]; require(snapshot['evidence_ref'])
            if snapshot['snapshot_status'] not in {'active','paused','left'} or stamp(snapshot['snapshot_at'])!=now: raise ValueError()
            history=[]
            for x in e:
                require(x['event_id'],x['evidence_ref'])
                if x['event_id'] in dup or x['evidence_ref'] in refs: raise ValueError()
                t=stamp(x['effective_at'])
                if x['transition'] not in {'join','active','pause','resume','leave'}: raise ValueError()
                if t>now: future+=1
                else: history.append((t,x['transition']))
            if len(set(t for t,_ in history))!=len(history): raise ValueError()
            if not history: status='missing_effective_history'
            else:
                current=None
                for _,transition in sorted(history):
                    allowed={'join':({None,'left'},'active'),'active':({'active'},'active'),'pause':({'active'},'paused'),'resume':({'paused'},'active'),'leave':({'active','paused'},'left')}
                    from_states,nxt=allowed[transition]
                    if current not in from_states: raise ValueError()
                    current=nxt
                state=current; status='matched' if state==snapshot['snapshot_status'] else 'status_mismatch'
        except ValueError: pass
        out[mid]={'status':status,'effective_status':state,'future_events_excluded':future}
    return {'members':out,**summary([x['status'] for x in out.values()],{'matched'})}

if __name__ == "__main__": main()
