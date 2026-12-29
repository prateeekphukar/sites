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

TITLE = 'Decorative Print Spool Usage Balance Reconcile'
INPUTS = ['spools', 'events']

def run(spools,events,now):
    ss=rows(spools,"spool revision window_start window_end opening_grams closing_grams complete_log zero_usage_events_affirmed spool_admin snapshot_at evidence")
    ee=rows(events,"spool revision usage_key decorative_job outcome used_grams observation_id occurred_at evidence")
    sg=group(ss,lambda r:r['spool']);eg=group(ee,lambda r:r['spool']);refs=duplicates(ss+ee,lambda r:r['evidence'])
    sids=duplicates(ss,lambda r:r['spool_admin']);oids=duplicates(ee,lambda r:r['observation_id']);keys=duplicates(ee,lambda r:(r['spool'],r['usage_key']))
    out=[]
    for k in sorted(set(sg)|set(eg)):
        s,e=sg[k],eg[k];opening=closing=used=calculated=diff=None;status='hold_invalid'
        try:
            require(k)
            if len(s)!=1:status='hold_missing_or_duplicate_spool'
            else:
                q=s[0];require(q['revision'],q['spool_admin'],q['evidence'])
                if q['spool_admin'] in sids or q['evidence'] in refs or q['complete_log']!='yes' or q['zero_usage_events_affirmed'] not in {'yes','no'} or stamp(q['snapshot_at'])!=now:raise ValueError()
                start,end=stamp(q['window_start']),stamp(q['window_end'])
                if not start<end<=now:raise ValueError()
                opening=quantity(q['opening_grams']);closing=quantity(q['closing_grams'])
                if (not e and q['zero_usage_events_affirmed']!='yes') or (e and q['zero_usage_events_affirmed']=='yes'):status='hold_zero_affirmation_conflict'
                else:
                    total=Decimal(0)
                    for x in e:
                        require(x['usage_key'],x['decorative_job'],x['observation_id'],x['evidence'])
                        if not re.fullmatch(r'(?:ORNAMENT|DISPLAY-TAG)-[A-Z0-9_-]{1,32}',x['decorative_job']):raise ValueError()
                        if (k,x['usage_key']) in keys or x['observation_id'] in oids or x['evidence'] in refs or x['revision']!=q['revision'] or x['outcome'] not in {'completed','abandoned'} or not start<=stamp(x['occurred_at'])<end:raise ValueError()
                        total+=quantity(x['used_grams'])
                    used=total
                    if total>opening:status='hold_excess_usage'
                    else:
                        calculated=opening-total;diff=calculated-closing;status='aligned' if diff==0 else 'variance'
        except (ValueError,OverflowError,InvalidOperation):pass
        out.append({'spool':k,'opening_grams':fmt(opening) if opening is not None else None,'closing_grams':fmt(closing) if closing is not None else None,'recorded_used_grams':fmt(used) if used is not None else None,'calculated_remaining_grams':fmt(calculated) if calculated is not None else None,'difference_grams':fmt(diff) if diff is not None else None,'status':status})
    return {'spools':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
