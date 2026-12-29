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

TITLE = 'Music Recital Running Order Duration Audit'
INPUTS = ['events', 'slots', 'observations']

def run(events,slots,observations,now):
    ee=rows(events,"event revision window_seconds event_admin snapshot_at evidence")
    ss=rows(slots,"event revision slot position planned_seconds transition_seconds slot_admin snapshot_at evidence")
    oo=rows(observations,"event revision slot position observed_seconds transition_seconds observation_id observed_at evidence")
    key=lambda r:r['event']
    eg=group(ee,key);sg=group(ss,key);og=group(oo,key)
    refs=duplicates(ee+ss+oo,lambda r:r['evidence']);eids=duplicates(ee,lambda r:r['event_admin']);sids=duplicates(ss,lambda r:r['slot_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    out=[]
    for k in sorted(set(eg)|set(sg)|set(og)):
        e,s,o=eg[k],sg[k],og[k];valid=False;window=None;den=matched=0;reports=[];positions=[];planned=recorded=0
        try:
            require(k)
            if len(e)!=1:raise ValueError()
            q=e[0];require(q['revision'],q['event_admin'],q['evidence'])
            if q['event_admin'] in eids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            window=number(q['window_seconds']) if q['window_seconds']!='' else None;valid=True
        except (ValueError,OverflowError):pass
        a=group(s,lambda r:r['slot']);b=group(o,lambda r:r['slot'])
        uncertain=False
        for sk in sorted(set(a)|set(b)):
            x,y=a[sk],b[sk];state='hold_invalid'
            if x:
                if sk and k:den+=1
                else:uncertain=True
            try:
                require(sk)
                if not valid:state='hold_event'
                elif len(x)!=1 or len(y)>1:state='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['slot_admin'],z['evidence'])
                    if z['slot_admin'] in sids or z['evidence'] in refs or z['revision']!=q['revision'] or stamp(z['snapshot_at'])!=now:raise ValueError()
                    pos=number(z['position'],1);positions.append(pos)
                    expected=number(z['planned_seconds'])+number(z['transition_seconds'])
                    if not y:state='missing_observation'
                    else:
                        r=y[0];require(r['observation_id'],r['evidence'])
                        if r['observation_id'] in oids or r['evidence'] in refs or r['revision']!=q['revision'] or stamp(r['observed_at'])>now:raise ValueError()
                        if number(r['position'],1)!=pos:state='hold_order'
                        else:
                            obs=number(r['observed_seconds'])+number(r['transition_seconds'])
                            matched+=1;planned+=expected;recorded+=obs;state='comparable'
            except (ValueError,OverflowError):pass
            reports.append({'slot':sk,'status':state})
        complete=valid and den>0 and not uncertain and den==matched and all(x['status']=='comparable' for x in reports) and sorted(positions)==list(range(1,den+1))
        status='hold_incomplete_or_order' if not complete else ('hold_window_exceeded' if window is not None and recorded>window else 'comparable')
        out.append({'event':k,'window_seconds':window,'required_slots':den,'comparable_slots':matched,'planned_seconds':planned if complete else None,'recorded_seconds':recorded if complete else None,'difference_seconds':recorded-planned if complete else None,'slots':reports,'status':status})
    return {'events':out,**summary([r['status'] for r in out],{'comparable'})}

if __name__ == "__main__": main()
