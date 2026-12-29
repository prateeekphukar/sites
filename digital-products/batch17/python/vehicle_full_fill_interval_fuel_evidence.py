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

TITLE = 'Vehicle Full Fill Interval Fuel Evidence'
INPUTS = ['intervals', 'fills']

def run(intervals,fills,now):
    ii=rows(intervals,"vehicle interval version distance_unit volume_unit opening_odo closing_odo opening_at closing_at complete_log interval_admin snapshot_at evidence")
    ff=rows(fills,"vehicle interval version distance_unit volume_unit odo volume kind fill_id observed_at evidence")
    key=lambda r:(r['vehicle'],r['interval'])
    ig=group(ii,key);fg=group(ff,key);refs=duplicates(ii+ff,lambda r:r['evidence'])
    iids=duplicates(ii,lambda r:r['interval_admin']);fids=duplicates(ff,lambda r:r['fill_id'])
    # Separate intervals cannot overlap or share an endpoint on this v1 ledger.
    # This also prevents double-use of a boundary fill without guessing anchor identity.
    blocked=set(); scopes=defaultdict(list)
    for k,g in ig.items():
        if len(g)!=1 or not all(k):continue
        q=g[0]
        try:
            ta,tb=stamp(q['opening_at']),stamp(q['closing_at'])
            a,b=number(q['opening_odo']),number(q['closing_odo'])
            if ta<tb and a<b:scopes[k[0]].append((k,ta,tb,a,b,q['distance_unit']))
        except (ValueError,OverflowError):pass
    for scope_rows in scopes.values():
        for index,(k,ta,tb,a,b,du) in enumerate(scope_rows):
            for other,oa,ob,x,y,ou in scope_rows[index+1:]:
                if max(ta,oa)<=min(tb,ob) or (du==ou and max(a,x)<=min(b,y)):
                    blocked.update((k,other))
    out=[]
    for k in sorted(set(ig)|set(fg)):
        i,f=ig[k],fg[k];status='hold_invalid';du=vu=None;distance=None;amount=ratio=None
        try:
            require(*k)
            if len(i)!=1:status='hold_missing_or_duplicate_interval'
            elif k in blocked:status='hold_overlapping_or_touching_intervals'
            else:
                q=i[0];require(q['version'],q['interval_admin'],q['evidence'])
                du,vu=q['distance_unit'],q['volume_unit']
                if du not in {'km','mi'} or vu not in {'L','gal'} or q['interval_admin'] in iids or q['evidence'] in refs or q['complete_log']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
                a,b=number(q['opening_odo']),number(q['closing_odo']);ta,tb=stamp(q['opening_at']),stamp(q['closing_at'])
                if a>=b or not ta<tb<=now:status='hold_nonpositive_or_invalid_interval'
                else:
                    distance=b-a;opening=closing=0;total=Decimal(0);ordered=[];times=set()
                    for x in f:
                        require(x['fill_id'],x['evidence'])
                        if x['fill_id'] in fids or x['evidence'] in refs or x['version']!=q['version'] or x['distance_unit']!=du or x['volume_unit']!=vu:raise ValueError()
                        at=stamp(x['observed_at']);odo=number(x['odo']);vol=quantity(x['volume'],positive=True)
                        if at in times or not ta<=at<=tb or not a<=odo<=b:raise ValueError()
                        times.add(at);ordered.append((at,odo))
                        kind=x['kind']
                        if kind=='opening_full' and (at,odo)==(ta,a):opening+=1
                        elif kind=='closing_full' and (at,odo)==(tb,b):closing+=1;total+=vol
                        elif kind=='partial' and ta<at<tb:total+=vol
                        else:raise ValueError()
                    seq=[n for _,n in sorted(ordered)]
                    if seq!=sorted(seq):raise ValueError()
                    if opening!=1 or closing!=1:status='hold_missing_or_duplicate_anchor'
                    elif total<=0:status='hold_nonpositive_volume'
                    else:
                        amount=fmt(total);ratio=fmt(Decimal(distance)/total);status='recorded_interval'
        except (ValueError,OverflowError,InvalidOperation):pass
        out.append({'vehicle':k[0],'interval':k[1],'distance_unit':du,'volume_unit':vu,'distance':distance,'closing_plus_partials':amount,'distance_per_volume':ratio,'status':status})
    return {'intervals':out,**summary([r['status'] for r in out],{'recorded_interval'})}

if __name__ == "__main__": main()
