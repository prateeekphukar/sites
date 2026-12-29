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

TITLE = 'Language correction recurrence review'
INPUTS = ['baselines', 'observations']

def run(baselines,observations,now):
    bb=rows(baselines,"correction_id learner_alias error_key baseline_context baseline_at outcome evidence_ref")
    oo=rows(observations,"observation_id correction_id learner_alias error_key later_context observed_at evaluator_outcome evidence_ref")
    bg=group(bb,lambda r:r['correction_id']); og=group(oo,lambda r:r['correction_id'])
    ids=duplicates(oo,lambda r:r['observation_id']); refs=duplicates(bb+oo,lambda r:r['evidence_ref']); out={}
    for cid in sorted(set(bg)|set(og)):
        b,o=bg[cid],og[cid];status='hold_invalid_baseline';results=[]
        try:
            require(cid)
            if len(b)!=1: raise ValueError()
            q=b[0];require(q['learner_alias'],q['error_key'],q['baseline_context'],q['evidence_ref'])
            base=stamp(q['baseline_at'])
            if base>now or q['outcome']!='verified_correction' or q['evidence_ref'] in refs: raise ValueError()
            groups=group(o,lambda x:x['later_context'])
            for x in o:
                st='hold_invalid'
                try:
                    require(x['observation_id'],x['later_context'])
                    if x['observation_id'] in ids or len(groups[x['later_context']])!=1: st='hold_duplicate_observation'
                    elif x['later_context']==q['baseline_context']: st='hold_replayed_context'
                    elif (x['learner_alias'],x['error_key'])!=(q['learner_alias'],q['error_key']): st='hold_key_mismatch'
                    elif not base<stamp(x['observed_at'])<=now: raise ValueError()
                    elif x['evaluator_outcome']=='unassessed': st='unassessed_recorded'
                    elif x['evaluator_outcome'] in {'recurrence','corrected'}:
                        require(x['evidence_ref'])
                        if x['evidence_ref'] in refs: raise ValueError()
                        st=x['evaluator_outcome']+'_recorded'
                    else: raise ValueError()
                except ValueError: pass
                results.append({'observation_id':x['observation_id'],'later_context':x['later_context'],'status':st})
            results.sort(key=lambda x:(x['observation_id'],x['later_context']))
            status='observations_recorded' if results and all(x['status'] in {'recurrence_recorded','corrected_recorded'} for x in results) else 'review_incomplete' if results else 'not_reassessed'
        except ValueError: pass
        out[cid]={'status':status,'observations':results,'assessed_count':sum(x['status'] in {'recurrence_recorded','corrected_recorded'} for x in results),'recurrence_count':sum(x['status']=='recurrence_recorded' for x in results)}
    return {'corrections':out,'counts':dict(sorted(Counter(x['status'] for x in out.values()).items()))}

if __name__ == "__main__": main()
