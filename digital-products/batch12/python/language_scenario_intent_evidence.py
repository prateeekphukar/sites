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

TITLE = 'Language scenario explicit intent evidence'
INPUTS = ['attempts', 'requirements', 'evaluations']

def run(attempts,requirements,evaluations,now):
    aa=rows(attempts,"attempt_id scenario_id version attempted_at evidence_ref")
    rr=rows(requirements,"scenario_id version intent_id evidence_ref")
    ee=rows(evaluations,"evaluation_id attempt_id scenario_id version intent_id outcome evaluated_at evidence_ref")
    ag=group(aa,lambda r:r['attempt_id']); rg=group(rr,lambda r:(r['scenario_id'],r['version'])); eg=group(ee,lambda r:r['attempt_id'])
    ed=duplicates(ee,lambda r:r['evaluation_id']); refs=duplicates(aa+rr+ee,lambda r:r['evidence_ref']); out={}
    for aid in sorted(set(ag)|set(eg)):
        a,e=ag[aid],eg[aid];status='hold_invalid';details=[];n=None;verified=None;demonstrated=None
        try:
            require(aid)
            if len(a)!=1: raise ValueError()
            q=a[0];require(q['scenario_id'],q['version'],q['evidence_ref'])
            when=stamp(q['attempted_at'])
            if when>now or q['evidence_ref'] in refs: raise ValueError()
            needs=rg.get((q['scenario_id'],q['version']),[]); expected=set()
            for x in needs:
                require(x['intent_id'],x['evidence_ref'])
                if x['intent_id'] in expected or x['evidence_ref'] in refs: raise ValueError()
                expected.add(x['intent_id'])
            if not expected: status='hold_no_requirements'
            else:
                n=len(expected);verified=0;demonstrated=0
                gt=group(e,lambda x:x['intent_id'])
                for intent in sorted(expected|set(gt)):
                    xs=gt[intent];st='hold_invalid'
                    try:
                        require(intent)
                        if len(xs)>1: st='hold_duplicate_intent'
                        elif intent not in expected: st='unexpected_intent'
                        elif not xs: st='missing_evaluation'
                        else:
                            x=xs[0];require(x['evaluation_id'])
                            if x['evaluation_id'] in ed or not when<=stamp(x['evaluated_at'])<=now: raise ValueError()
                            if (x['scenario_id'],x['version'])!=(q['scenario_id'],q['version']): st='hold_wrong_version'
                            elif x['outcome']=='unassessed': st='unassessed_recorded'
                            elif x['outcome'] in {'demonstrated','not_demonstrated'}:
                                require(x['evidence_ref'])
                                if x['evidence_ref'] in refs: raise ValueError()
                                st=x['outcome']+'_recorded';verified+=1
                                demonstrated+=int(x['outcome']=='demonstrated')
                            else: raise ValueError()
                    except ValueError: pass
                    details.append({'intent_id':intent,'status':st})
                status='all_required_assessed' if verified==n and len(details)==n else 'review_incomplete'
        except ValueError: pass
        out[aid]={'status':status,'required_count':n,'verified_assessed_count':verified,'demonstrated_count':demonstrated,'assessment_coverage':fmt(Decimal(verified)/n) if n else None,'demonstrated_fraction_of_required':fmt(Decimal(demonstrated)/n) if n else None,'intents':details}
    return {'attempts':out,'counts':dict(sorted(Counter(x['status'] for x in out.values()).items()))}

if __name__ == "__main__": main()
