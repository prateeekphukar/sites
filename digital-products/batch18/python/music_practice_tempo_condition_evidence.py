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
        return [{k:v.strip() for k,v in r.items()} for r in data if any(v.strip() for v in r.values())]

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

TITLE = 'Music Practice Tempo Condition Evidence'
INPUTS = ['conditions', 'attempts']

def run(conditions,attempts,now):
    cc=rows(conditions,"exercise section revision context beat_unit target_bpm quality_threshold condition_admin snapshot_at evidence")
    aa=rows(attempts,"exercise section revision context beat_unit observed_bpm quality_score practice_minutes attempt_id observed_at evidence")
    key=lambda r:(r['exercise'],r['section'],r['context'])
    cg=group(cc,key);ag=group(aa,key);refs=duplicates(cc+aa,lambda r:r['evidence'])
    cids=duplicates(cc,lambda r:r['condition_admin']);aids=duplicates(aa,lambda r:r['attempt_id'])
    reports=[];results=[]
    for k in sorted(set(cg)|set(ag)):
        c,a=cg[k],ag[k];valid=False;status='hold_condition'
        try:
            require(*k)
            if len(c)!=1:raise ValueError()
            q=c[0];require(q['revision'],q['beat_unit'],q['condition_admin'],q['evidence'])
            if q['condition_admin'] in cids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            target=number(q['target_bpm'],1);threshold=number(q['quality_threshold'],0,100);valid=True
        except (ValueError,OverflowError):pass
        for r in a:
            state='hold_condition';minutes=None;bpm=None;quality=None
            if valid:
                state='hold_invalid_attempt'
                try:
                    require(r['attempt_id'],r['evidence'])
                    if r['attempt_id'] in aids or r['evidence'] in refs or r['revision']!=q['revision'] or r['beat_unit']!=q['beat_unit'] or stamp(r['observed_at'])>now:raise ValueError()
                    bpm=number(r['observed_bpm'],1);quality=number(r['quality_score'],0,100);minutes=number(r['practice_minutes'])
                    state='target_met' if bpm>=target and quality>=threshold else 'target_not_met'
                except (ValueError,OverflowError):pass
            results.append({'exercise':k[0],'section':k[1],'context':k[2],'attempt_id':r['attempt_id'],'bpm_recorded':bpm,'quality_recorded':quality,'minutes_recorded':minutes,'status':state})
        if valid:status='attempt_records_present' if a else 'missing_attempt'
        reports.append({'exercise':k[0],'section':k[1],'context':k[2],'status':status})
    return {'conditions':reports,'attempts':results,**summary([r['status'] for r in reports+results],{'attempt_records_present','target_met','target_not_met'})}

if __name__ == "__main__": main()
