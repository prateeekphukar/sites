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

TITLE = 'Report required partition coverage'
INPUTS = ['expected', 'received']

def run(expected,received,now):
    ee=rows(expected,"source_id partition_id period_start period_end")
    rr=rows(received,"record_id source_id partition_id period_start period_end received_at evidence_ref checksum")
    def key(r): return (r['source_id'],r['partition_id'])
    eg=group(ee,key); rg=group(rr,key)
    rd=duplicates(rr,lambda r:r['record_id']); refdup=duplicates(rr,lambda r:r['evidence_ref'])
    details=[]; covered=0; n=len(eg)
    for k in sorted(set(eg)|set(rg)):
        e,r=eg[k],rg[k]; status='hold_invalid'
        try:
            require(*k)
            if len(e)>1 or len(r)>1: status='hold_duplicate_partition'
            elif not e: status='unexpected_partition'
            else:
                start,end=stamp(e[0]['period_start']),stamp(e[0]['period_end'])
                if not start<end<=now: raise ValueError()
                if not r: status='missing_partition'
                else:
                    q=r[0]; require(q['record_id'],q['evidence_ref'],q['checksum'])
                    if q['record_id'] in rd or q['evidence_ref'] in refdup: status='hold_duplicate_evidence'
                    elif not re.fullmatch(r'[0-9a-f]{64}',q['checksum']): raise ValueError()
                    elif (stamp(q['period_start']),stamp(q['period_end']))!=(start,end): status='period_mismatch'
                    elif not end<=stamp(q['received_at'])<=now: raise ValueError()
                    else: status='covered'; covered+=1
        except ValueError: pass
        details.append({'source_id':k[0],'partition_id':k[1],'status':status})
    ss=summary([d['status'] for d in details],{'covered'})
    return {'partitions':details,'required_distinct_keys':n,'covered':covered,'coverage_fraction':covered/n if n else None,**ss}

if __name__ == "__main__": main()
