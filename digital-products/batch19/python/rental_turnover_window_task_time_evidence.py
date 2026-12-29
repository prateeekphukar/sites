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

TITLE = 'Rental Turnover Window Task Time Evidence'
INPUTS = ['windows', 'tasks', 'observations']

def run(windows,tasks,observations,now):
    ww=rows(windows,"property turnover revision window_start window_end window_admin snapshot_at evidence")
    tt=rows(tasks,"property turnover revision task required resource task_admin snapshot_at evidence")
    oo=rows(observations,"property turnover revision task resource start end observation_id recorded_at evidence")
    key=lambda r:(r['property'],r['turnover'])
    wg=group(ww,key);tg=group(tt,key);og=group(oo,key)
    refs=duplicates(ww+tt+oo,lambda r:r['evidence']);wids=duplicates(ww,lambda r:r['window_admin']);tids=duplicates(tt,lambda r:r['task_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    out=[]
    for k in sorted(set(wg)|set(tg)|set(og)):
        w,t,o=wg[k],tg[k],og[k];valid=False;den=0;uncertain=False;reports=[];intervals={}
        try:
            require(*k)
            if len(w)!=1:raise ValueError()
            q=w[0];require(q['revision'],q['window_admin'],q['evidence'])
            if q['window_admin'] in wids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            start,end=stamp(q['window_start']),stamp(q['window_end'])
            if start>=end or end>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        a=group(t,lambda r:r['task']);b=group(o,lambda r:r['task'])
        for task in sorted(set(a)|set(b)):
            x,y=a[task],b[task];req=None;status='hold_invalid'
            if x:
                flags={z['required'] for z in x}
                if flags=={'yes'} and all(k) and task:req=True;den+=1
                elif flags=={'no'} and all(k) and task:req=False
                else:uncertain=True
            try:
                require(task)
                if not valid:status='hold_window'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['task_admin'],z['evidence'])
                    if z['task_admin'] in tids or z['evidence'] in refs or req is None or z['revision']!=q['revision'] or stamp(z['snapshot_at'])!=now:raise ValueError()
                    if not y:status='missing_required' if req else 'optional_not_recorded'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or v['revision']!=q['revision'] or v['resource']!=z['resource']:raise ValueError()
                        lo,hi=stamp(v['start']),stamp(v['end']);seen=stamp(v['recorded_at'])
                        if lo>=hi:status='hold_nonpositive_or_reversed'
                        elif lo<start or hi>end:status='hold_outside_window'
                        elif not hi<=seen<=now:status='hold_evidence_time'
                        else:
                            intervals[task]=(lo,hi,v['resource']);status='recorded_interval'
            except (ValueError,OverflowError):pass
            reports.append({'task':task,'required':req,'status':status})
        conflicts=[]
        items=sorted(intervals.items())
        for i,(ta,(lo,hi,res)) in enumerate(items):
            if not res:continue
            for tb,(blo,bhi,br) in items[i+1:]:
                if res==br and max(lo,blo)<min(hi,bhi):conflicts.append([ta,tb])
        blocked={a for pair in conflicts for a in pair}
        for r in reports:
            if r['task'] in blocked:r['status']='hold_resource_overlap'
        recorded=sum(r['required'] is True and r['status']=='recorded_interval' for r in reports)
        complete=valid and den>0 and not uncertain and den==recorded and all(r['status'] in {'recorded_interval','optional_not_recorded'} for r in reports)
        # Aggregate sum is task-seconds, not elapsed window time; distinct resources can overlap.
        secs=None
        # Fractional timestamps are supported and the duration is formatted to microsecond precision.
        if complete:secs=fmt(sum((Decimal((hi-lo).days)*86400+Decimal((hi-lo).seconds)+Decimal((hi-lo).microseconds)/1000000 for lo,hi,res in intervals.values()),Decimal(0)))
        out.append({'property':k[0],'turnover':k[1],'required':den,'recorded':recorded,'coverage':fmt(Decimal(recorded)/den) if den and not uncertain else None,'task_seconds_total':secs,'same_resource_overlaps':conflicts,'tasks':reports,'status':'documented_set' if complete else 'hold_incomplete_or_conflict'})
    return {'turnovers':out,**summary([r['status'] for r in out],{'documented_set'})}

if __name__ == "__main__": main()
