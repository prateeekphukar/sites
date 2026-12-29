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

TITLE = 'Kitchen batch observed yield variance'
INPUTS = ['plans', 'outcomes']

def run(plans,outcomes,now):
    pp=rows(plans,"batch_id revision planned_qty unit portion_basis planned_at evidence_ref")
    oo=rows(outcomes,"observation_id batch_id revision actual_qty unit portion_basis observed_at evidence_ref")
    pg=group(pp,lambda r:r['batch_id']); og=group(oo,lambda r:r['batch_id'])
    ids=duplicates(oo,lambda r:r['observation_id']); refs=duplicates(pp+oo,lambda r:r['evidence_ref']); out={}
    for bid in sorted(set(pg)|set(og)):
        p,o=pg[bid],og[bid]; status='hold_invalid'; planned=actual=delta=ratio=variance_ratio=None
        try:
            require(bid)
            if len(p)>1 or len(o)>1: status='hold_duplicate_batch'
            elif not p: status='unexpected_observation'
            else:
                q=p[0]; require(q['revision'],q['unit'],q['portion_basis'],q['evidence_ref'])
                t=stamp(q['planned_at'])
                if q['evidence_ref'] in refs or t>now: raise ValueError()
                planned=quantity(q['planned_qty'],True)
                if not o: status='missing_observation'
                else:
                    x=o[0];require(x['observation_id'],x['evidence_ref'],x['revision'],x['unit'],x['portion_basis'])
                    if x['observation_id'] in ids or x['evidence_ref'] in refs or not t<=stamp(x['observed_at'])<=now: raise ValueError()
                    if (x['revision'],x['unit'],x['portion_basis'])!=(q['revision'],q['unit'],q['portion_basis']): status='hold_revision_or_basis'
                    elif not x['actual_qty']: status='hold_missing_actual'
                    else:
                        actual=quantity(x['actual_qty']);delta=actual-planned;ratio=actual/planned;variance_ratio=delta/planned
                        status='observed_yield_recorded'
        except ValueError: actual=delta=ratio=variance_ratio=None
        out[bid]={'status':status,'planned_qty':fmt(planned) if planned is not None else None,'actual_qty':fmt(actual) if actual is not None else None,'signed_variance':fmt(delta) if delta is not None else None,'actual_to_plan_ratio':fmt(ratio) if ratio is not None else None,'variance_to_plan_ratio':fmt(variance_ratio) if variance_ratio is not None else None}
    return {'batches':out,'counts':dict(sorted(Counter(x['status'] for x in out.values()).items()))}

if __name__ == "__main__": main()
