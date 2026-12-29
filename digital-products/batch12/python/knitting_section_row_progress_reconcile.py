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

TITLE = 'Knitting section row evidence reconciliation'
INPUTS = ['sections', 'records']

def run(sections,records,now):
    ss=rows(sections,"section_id version first_row last_row snapshot_at evidence_ref")
    rr=rows(records,"record_id section_id version state first_row last_row recorded_at evidence_ref")
    sg=group(ss,lambda r:r['section_id']); rg=group(rr,lambda r:r['section_id'])
    ids=duplicates(rr,lambda r:r['record_id']); refs=duplicates(ss+rr,lambda r:r['evidence_ref']);out={}
    for sid in sorted(set(sg)|set(rg)):
        s,r=sg[sid],rg[sid];status='hold_invalid';required=None;completed=None;gaps=None
        try:
            require(sid)
            if len(s)!=1: raise ValueError()
            q=s[0];require(q['version'],q['evidence_ref'])
            if q['evidence_ref'] in refs or stamp(q['snapshot_at'])!=now: raise ValueError()
            first,last=number(q['first_row'],1),number(q['last_row'],1)
            if first>last: raise ValueError()
            required=last-first+1
            if not r: status='not_observed'
            else:
                ranges=[];mark=[]
                for x in r:
                    require(x['record_id'],x['evidence_ref'])
                    if x['record_id'] in ids or x['evidence_ref'] in refs or x['version']!=q['version'] or stamp(x['recorded_at'])>now: raise ValueError()
                    if x['state']=='completed':
                        a,b=number(x['first_row'],1),number(x['last_row'],1)
                        if not first<=a<=b<=last: raise ValueError()
                        ranges.append((a,b))
                    elif x['state'] in {'zero_recorded','unknown'} and not x['first_row'] and not x['last_row']: mark.append(x['state'])
                    else: raise ValueError()
                if mark:
                    if len(mark)!=1 or ranges: raise ValueError()
                    if mark[0]=='unknown': status='unknown_recorded'
                    else: completed=0;gaps=[[first,last]];status='zero_recorded'
                elif ranges:
                    ranges.sort(); cursor=first;missing=[];total=0
                    for a,b in ranges:
                        if a<cursor: raise ValueError()
                        if a>cursor: missing.append([cursor,a-1])
                        total+=b-a+1;cursor=b+1
                    if cursor<=last: missing.append([cursor,last])
                    completed=total;gaps=missing;status='all_rows_recorded' if not missing else 'partial_with_gaps'
        except ValueError: completed=None;gaps=None
        out[sid]={'status':status,'required_rows':required,'completed_rows':completed,'missing_ranges':gaps,'completion_fraction':fmt(Decimal(completed)/required) if completed is not None and required else None}
    return {'sections':out,**summary([x['status'] for x in out.values()],{'all_rows_recorded'})}

if __name__ == "__main__": main()
