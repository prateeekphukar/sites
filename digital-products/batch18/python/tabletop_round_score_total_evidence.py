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

TITLE = 'Tabletop Round Score Total Evidence'
INPUTS = ['totals', 'required', 'points']

def signed(x):return -number(x[1:]) if x.startswith('-') else number(x)
def run(totals,required,points,now):
    tt=rows(totals,"session game revision participant reported_total total_admin snapshot_at evidence")
    rr=rows(required,"session game revision participant round_key round_admin snapshot_at evidence")
    pp=rows(points,"session game revision participant round_key points observation_id observed_at evidence")
    key=lambda r:(r['session'],r['participant']);tg=group(tt,key);rg=group(rr,key);pg=group(pp,key)
    refs=duplicates(tt+rr+pp,lambda r:r['evidence']);tids=duplicates(tt,lambda r:r['total_admin']);rids=duplicates(rr,lambda r:r['round_admin']);pids=duplicates(pp,lambda r:r['observation_id'])
    versions={k:{(x['game'],x['revision']) for x in g} for k,g in group(tt,lambda r:r['session']).items()}
    out=[]
    for k in sorted(set(tg)|set(rg)|set(pg)):
        t,r,p=tg[k],rg[k],pg[k];valid=False;declared=None;den=verified=0;uncertain=False;subtotal=0;reports=[]
        try:
            require(*k)
            if len(t)!=1:raise ValueError()
            q=t[0];require(q['game'],q['revision'],q['total_admin'],q['evidence'])
            if len(versions[k[0]])!=1 or q['total_admin'] in tids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            declared=signed(q['reported_total']);valid=True
        except (ValueError,OverflowError):pass
        a=group(r,lambda x:x['round_key']);b=group(p,lambda x:x['round_key'])
        for rk in sorted(set(a)|set(b)):
            x,y=a[rk],b[rk];status='hold_invalid';pts=None
            if x:
                if all(k) and rk:den+=1
                else:uncertain=True
            try:
                require(rk)
                if not valid:status='hold_total'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['round_admin'],z['evidence'])
                    if z['round_admin'] in rids or z['evidence'] in refs or z['game']!=q['game'] or z['revision']!=q['revision'] or stamp(z['snapshot_at'])!=now:raise ValueError()
                    if not y:status='missing_round'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in pids or v['evidence'] in refs or v['game']!=q['game'] or v['revision']!=q['revision'] or stamp(v['observed_at'])>now:raise ValueError()
                        pts=signed(v['points']);subtotal+=pts;verified+=1;status='recorded'
            except (ValueError,OverflowError):pass
            reports.append({'round_key':rk,'points':pts,'status':status})
        complete=valid and den>0 and not uncertain and den==verified and all(x['status']=='recorded' for x in reports)
        diff=subtotal-declared if complete else None
        out.append({'session':k[0],'participant':k[1],'reported_total':declared,'required_rounds':den,'recorded_rounds':verified,'coverage':fmt(Decimal(verified)/den) if den and not uncertain else None,'sum_points':subtotal if complete else None,'difference':diff,'rounds':reports,'status':'aligned' if complete and diff==0 else 'variance' if complete else 'hold_incomplete'})
    return {'participants':out,**summary([x['status'] for x in out],{'aligned'})}

if __name__ == "__main__": main()
