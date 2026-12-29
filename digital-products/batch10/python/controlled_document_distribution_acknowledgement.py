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

TITLE = 'Controlled document distribution acknowledgement'
INPUTS = ['documents', 'recipients', 'acknowledgements']

def run(documents,recipients,acknowledgements,now):
    dd=rows(documents,"doc_id revision issued_at issue_evidence")
    ee=rows(recipients,"doc_id recipient_id")
    aa=rows(acknowledgements,"ack_id doc_id recipient_id revision received_at acknowledged_at evidence_ref")
    dg=group(dd,lambda r:r['doc_id']); key=lambda r:(r['doc_id'],r['recipient_id']); eg=group(ee,key); ag=group(aa,key)
    ad=duplicates(aa,lambda r:r['ack_id']); refs=duplicates(aa,lambda r:r['evidence_ref']); out=[]
    for k in sorted(set(eg)|set(ag)):
        d,e,a=dg.get(k[0],[]),eg[k],ag[k]; status='hold_invalid'
        try:
            require(*k)
            if len(d)!=1 or len(e)>1 or len(a)>1: status='hold_duplicate_or_missing_master'
            elif not e: status='unexpected_acknowledgement'
            else:
                q=d[0]; require(q['revision'],q['issue_evidence']); issued=stamp(q['issued_at'])
                if issued>now: raise ValueError()
                if not a: status='missing_acknowledgement'
                else:
                    q2=a[0]; require(q2['ack_id'],q2['revision'],q2['evidence_ref'])
                    if q2['ack_id'] in ad or q2['evidence_ref'] in refs: status='hold_duplicate_ack_evidence'
                    elif q2['revision']!=q['revision']: status='wrong_revision'
                    elif not issued<=stamp(q2['received_at'])<=stamp(q2['acknowledged_at'])<=now: raise ValueError()
                    else: status='exact_revision_ack_recorded'
        except ValueError: pass
        out.append({'doc_id':k[0],'recipient_id':k[1],'status':status})
    # An issued document without any designated recipient does not prove distribution coverage.
    represented={k[0] for k in eg}; unassigned=sorted(set(dg)-represented)
    s=summary([x['status'] for x in out],{'exact_revision_ack_recorded'})
    s['all_aligned'] &= not unassigned
    return {'assignments':out,'documents_without_recipients':unassigned,**s}

if __name__ == "__main__": main()
