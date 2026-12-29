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

TITLE = 'Superseded document copy retrieval audit'
INPUTS = ['documents', 'copies', 'events']

def run(documents,copies,events,now):
    dd=rows(documents,"doc_id current_revision issued_at issue_evidence")
    cc=rows(copies,"copy_id doc_id location_alias recorded_revision")
    ee=rows(events,"event_id copy_id action replacement_revision event_at evidence_ref")
    dg=group(dd,lambda r:r['doc_id']); cg=group(cc,lambda r:r['copy_id']); eg=group(ee,lambda r:r['copy_id'])
    ed=duplicates(ee,lambda r:r['event_id']); refs=duplicates(ee,lambda r:r['evidence_ref']); out={}
    for cid in sorted(set(cg)|set(eg)):
        c,e=cg[cid],eg[cid]; status='hold_invalid'
        try:
            require(cid)
            if len(c)>1 or len(e)>1: status='hold_duplicate_copy_or_event'
            elif not c: status='unexpected_event'
            else:
                x=c[0]; require(x['doc_id'],x['location_alias'],x['recorded_revision']); d=dg.get(x['doc_id'],[])
                if len(d)!=1: raise ValueError()
                master=d[0]; require(master['current_revision'],master['issue_evidence']); issued=stamp(master['issued_at'])
                if issued>now: raise ValueError()
                if not e: status='current_copy_recorded' if x['recorded_revision']==master['current_revision'] else 'missing_retrieval_evidence'
                else:
                    y=e[0]; require(y['event_id'],y['evidence_ref']); time=stamp(y['event_at'])
                    if y['event_id'] in ed or y['evidence_ref'] in refs: status='hold_duplicate_evidence'
                    elif x['recorded_revision']==master['current_revision'] or not issued<=time<=now: raise ValueError()
                    elif y['action']=='withdrawn' and not y['replacement_revision']: status='withdrawal_recorded'
                    elif y['action']=='replaced' and y['replacement_revision']==master['current_revision']: status='replacement_recorded'
                    else: status='hold_action_or_revision'
        except ValueError: pass
        out[cid]=status
    missing_docs=sorted(set(dg)-{x['doc_id'] for x in cc}); s=summary(list(out.values()),{'withdrawal_recorded','replacement_recorded','current_copy_recorded'}); s['all_aligned'] &= not missing_docs
    return {'copies':out,'documents_without_known_copies':missing_docs,**s}

if __name__ == "__main__": main()
