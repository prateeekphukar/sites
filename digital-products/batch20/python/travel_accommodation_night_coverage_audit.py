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

TITLE = 'Travel Accommodation Night Coverage Audit'
INPUTS = ['windows', 'bookings', 'observations']

from datetime import date
def day(s):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}",s):raise ValueError()
    return date.fromisoformat(s)
def run(windows,bookings,observations,now):
    ww=rows(windows,"trip group_alias revision start_date end_date window_admin snapshot_at evidence")
    bb=rows(bookings,"trip group_alias revision lodging_key reference_alias start_date end_date booking_admin snapshot_at evidence")
    oo=rows(observations,"trip group_alias revision lodging_key reference_alias start_date end_date state observation_id observed_at evidence")
    key=lambda r:(r['trip'],r['group_alias']);wg=group(ww,key);bg=group(bb,key);og=group(oo,key)
    groups={k:{r['group_alias'] for r in g} for k,g in group(ww,lambda r:r['trip']).items()}
    refs=duplicates(ww+bb+oo,lambda r:r['evidence']);wids=duplicates(ww,lambda r:r['window_admin']);bids=duplicates(bb,lambda r:r['booking_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    ref_aliases=duplicates(bb,lambda r:(r['trip'],r['group_alias'],r['reference_alias']))
    out=[]
    for k in sorted(set(wg)|set(bg)|set(og)):
        w,b,o=wg[k],bg[k],og[k];valid=False;expected=None;covered=None;gaps=[];overlaps=[];reports=[]
        try:
            require(*k)
            if len(w)!=1:raise ValueError()
            q=w[0];require(q['revision'],q['window_admin'],q['evidence'])
            if q['window_admin'] in wids or q['evidence'] in refs or len(groups[k[0]])!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
            a,z=day(q['start_date']),day(q['end_date'])
            if a>z:raise ValueError()
            expected=(z-a).days;point=Counter({a:0,z:0});valid=True
        except (ValueError,OverflowError):pass
        c=group(b,lambda r:r['lodging_key']);d=group(o,lambda r:r['lodging_key'])
        for bk in sorted(set(c)|set(d)):
            x,y=c[bk],d[bk];status='hold_invalid'
            try:
                require(bk)
                if not valid:status='hold_window'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    p=x[0];require(p['reference_alias'],p['booking_admin'],p['evidence'])
                    if p['booking_admin'] in bids or p['evidence'] in refs or (k[0],k[1],p['reference_alias']) in ref_aliases or p['revision']!=q['revision'] or stamp(p['snapshot_at'])!=now:raise ValueError()
                    lo,hi=day(p['start_date']),day(p['end_date'])
                    if lo>=hi:status='hold_nonpositive_or_reversed'
                    elif lo<a or hi>z:status='hold_outside_window'
                    elif not y:status='missing_observation'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or any(v[f]!=p[f] for f in ['revision','reference_alias','start_date','end_date']) or stamp(v['observed_at'])>now:raise ValueError()
                        if v['state']!='confirmed':status='hold_not_confirmed'
                        else:
                            point[lo]+=1;point[hi]-=1;status='recorded_confirmed'
            except (ValueError,OverflowError):pass
            reports.append({'lodging_key':bk,'status':status})
        if valid:
            depth=0;prior=a;covered=0
            for daypoint in sorted(point):
                if daypoint>prior:
                    n=(daypoint-prior).days;seg={'start_date':prior.isoformat(),'end_date':daypoint.isoformat(),'nights':n}
                    if depth==0:gaps.append(seg)
                    else:
                        covered+=n
                        if depth>1:overlaps.append({**seg,'active_bookings':depth})
                depth+=point[daypoint];prior=daypoint
        complete=valid and not gaps and not overlaps and all(r['status']=='recorded_confirmed' for r in reports)
        status='zero_window' if complete and expected==0 else 'aligned' if complete else 'hold_incomplete_or_overlap'
        out.append({'trip':k[0],'group_alias':k[1],'expected_nights':expected,'confirmed_union_nights':covered,'gaps':gaps,'overlaps':overlaps,'lodgings':reports,'status':status})
    return {'trips':out,**summary([r['status'] for r in out],{'aligned','zero_window'})}

if __name__ == "__main__": main()
