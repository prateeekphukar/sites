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

TITLE = 'Pet sitter nonmedical routine task evidence'
INPUTS = ['expected', 'observed']

TASKS={'clean_litter_area','wash_bowl','replace_towel','record_play_session','tidy_pet_area','restock_waste_bags'}
def run(expected,observed,now):
    e=rows(expected,"pet_alias visit_id task_key window_start window_end expectation_ref")
    o=rows(observed,"record_id pet_alias visit_id task_key state recorded_at evidence_ref")
    key=lambda r:(r['pet_alias'],r['visit_id'],r['task_key']); eg=group(e,key); og=group(o,key)
    od=duplicates(o,lambda r:r['record_id']); refs=duplicates(o,lambda r:r['evidence_ref']); erefs=duplicates(e,lambda r:r['expectation_ref']); out=[]
    for k in sorted(set(eg)|set(og)):
        a,b=eg[k],og[k]; status='hold_invalid'
        try:
            require(*k)
            if k[2] not in TASKS: raise ValueError()
            if len(a)>1 or len(b)>1: status='hold_duplicate_occurrence'
            elif not a: status='unexpected_record'
            else:
                q=a[0]; require(q['expectation_ref'])
                if q['expectation_ref'] in erefs: raise ValueError()
                start,end=stamp(q['window_start']),stamp(q['window_end'])
                if start>=end: raise ValueError()
                if not b: status='not_due_yet' if now<end else 'missing_evidence'
                else:
                    x=b[0]; require(x['record_id'])
                    if x['record_id'] in od: raise ValueError()
                    when=stamp(x['recorded_at'])
                    if not start<=when<end or when>now: raise ValueError()
                    if x['state']=='unknown': status='unknown_recorded'
                    elif x['state'] in {'done','skipped'}:
                        require(x['evidence_ref'])
                        if x['evidence_ref'] in refs: raise ValueError()
                        status=x['state']+'_recorded'
                    else: raise ValueError()
        except ValueError: pass
        out.append({'pet_alias':k[0],'visit_id':k[1],'task_key':k[2],'status':status})
    counts=dict(sorted(Counter(q['status'] for q in out).items()))
    return {'occurrences':out,'counts':counts}

if __name__ == "__main__": main()
