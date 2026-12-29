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

TITLE = 'Podcast Chapter Marker Version Audit'
INPUTS = ['episodes', 'required', 'markers']

def run(episodes,required,markers,now):
    ee=rows(episodes,"episode revision duration_ms first_zero min_spacing_ms episode_admin snapshot_at evidence")
    rr=rows(required,"episode revision chapter position chapter_admin snapshot_at evidence")
    mm=rows(markers,"episode revision chapter start_ms marker_id observed_at evidence")
    key=lambda r:r['episode'];eg=group(ee,key);rg=group(rr,key);mg=group(mm,key)
    refs=duplicates(ee+rr+mm,lambda r:r['evidence']);eids=duplicates(ee,lambda r:r['episode_admin']);rids=duplicates(rr,lambda r:r['chapter_admin']);mids=duplicates(mm,lambda r:r['marker_id'])
    out=[]
    for k in sorted(set(eg)|set(rg)|set(mg)):
        e,r,m=eg[k],rg[k],mg[k];valid=False;duration=None;spacing=None;den=verified=0;uncertain=False;reports=[];ordered=[]
        try:
            require(k)
            if len(e)!=1:raise ValueError()
            q=e[0];require(q['revision'],q['episode_admin'],q['evidence'])
            if q['episode_admin'] in eids or q['evidence'] in refs or q['first_zero'] not in {'yes','no'} or stamp(q['snapshot_at'])!=now:raise ValueError()
            duration=number(q['duration_ms'],1);spacing=number(q['min_spacing_ms']) if q['min_spacing_ms']!='' else 0;valid=True
        except (ValueError,OverflowError):pass
        a=group(r,lambda x:x['chapter']);b=group(m,lambda x:x['chapter'])
        for ch in sorted(set(a)|set(b)):
            x,y=a[ch],b[ch];status='hold_invalid';start=None;pos=None
            if x:
                if ch and k:den+=1
                else:uncertain=True
            try:
                require(ch)
                if not valid:status='hold_episode'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['chapter_admin'],z['evidence'])
                    if z['chapter_admin'] in rids or z['evidence'] in refs or z['revision']!=q['revision'] or stamp(z['snapshot_at'])!=now:raise ValueError()
                    pos=number(z['position'],1)
                    if not y:status='missing_marker'
                    else:
                        v=y[0];require(v['marker_id'],v['evidence'])
                        if v['marker_id'] in mids or v['evidence'] in refs or v['revision']!=q['revision'] or stamp(v['observed_at'])>now:raise ValueError()
                        start=number(v['start_ms'])
                        if start>=duration:status='hold_outside_duration'
                        else:
                            ordered.append((pos,start,ch));status='marker_recorded';verified+=1
            except (ValueError,OverflowError):pass
            reports.append({'chapter':ch,'position':pos,'start_ms':start,'status':status})
        ordered.sort();complete=valid and den>0 and not uncertain and den==verified and all(x['status']=='marker_recorded' for x in reports)
        order_ok=complete and [z[0] for z in ordered]==list(range(1,den+1)) and (q['first_zero']=='no' or ordered[0][1]==0) and all(y[1]>x[1] and y[1]-x[1]>=spacing for x,y in zip(ordered,ordered[1:]))
        out.append({'episode':k,'duration_ms':duration,'required':den,'recorded_markers':verified,'coverage':fmt(Decimal(verified)/den) if den and not uncertain else None,'chapters':reports,'status':'aligned' if order_ok else 'hold_spacing_or_order' if complete else 'hold_incomplete'})
    return {'episodes':out,**summary([x['status'] for x in out],{'aligned'})}

if __name__ == "__main__": main()
