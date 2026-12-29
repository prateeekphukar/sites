"""Peedeefff original standalone offline evidence review; no side effects."""
import argparse,csv,json,re
from collections import Counter,defaultdict
from datetime import datetime,timezone
from decimal import Decimal,InvalidOperation,getcontext,ROUND_HALF_EVEN
getcontext().prec=50
getcontext().rounding=ROUND_HALF_EVEN
def rows(path,fields):
    with open(path,encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f,strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames))!=len(reader.fieldnames) or not set(fields.split())<=set(reader.fieldnames):raise ValueError("missing or duplicate headers")
        data=list(reader)
        if any(None in r or any(v is None for v in r.values()) for r in data):raise ValueError("malformed CSV row")
        return [{k:v.strip() for k,v in r.items()} for r in data if any(v.strip() for v in r.values())]
def stamp(value):
    d=datetime.fromisoformat(value.replace("Z","+00:00"))
    if d.tzinfo is None or d.utcoffset() is None:raise ValueError("explicit timezone required")
    return d.astimezone(timezone.utc)
def number(value,minimum=0,maximum=1000000000):
    if not value or not value.isascii() or not value.isdigit() or len(value)>10:raise ValueError("integer required")
    n=int(value)
    if not minimum<=n<=maximum:raise ValueError("out of bounds")
    return n
def require(*fields):
    if not all(fields):raise ValueError("blank identifier/evidence")
def group(records,key):
    out=defaultdict(list)
    for r in records:out[key(r)].append(r)
    return out
def duplicates(records,key):
    return {k for k,v in group(records,key).items() if not k or len(v)>1}
def summary(statuses,good):
    return {"counts":dict(sorted(Counter(statuses).items())),"all_aligned":bool(statuses) and all(s in good for s in statuses)}
def fmt(n):
    return format(n.quantize(Decimal("0.000001")),"f")
def main():
    p=argparse.ArgumentParser(description=TITLE)
    for name in INPUTS:p.add_argument(name)
    p.add_argument("--as-of",required=True,help="Explicit timezone-aware cutoff")
    a=p.parse_args()
    try:result=run(*(getattr(a,n) for n in INPUTS),stamp(a.as_of))
    except (ValueError,OSError,OverflowError,csv.Error,InvalidOperation):p.exit(2,"Invalid input: check CSV headers, cutoff timezone and values.\n")
    print(json.dumps(result,indent=2,sort_keys=True))
TITLE = 'Video Edit Source Range Duration Reconcile'
INPUTS = ['sources', 'ranges', 'reports']

def run(sources,ranges,reports,now):
    ss=rows(sources,"clip revision source_duration_ms source_admin evidence_from snapshot_at evidence")
    rr=rows(ranges,"clip revision segment in_ms out_ms range_admin observed_at evidence")
    pp=rows(reports,"clip revision segment reported_duration_ms report_id observed_at evidence")
    key=lambda r:r['clip'];sg=group(ss,key);rg=group(rr,key);pg=group(pp,key)
    refs=duplicates(ss+rr+pp,lambda r:r['evidence']);sids=duplicates(ss,lambda r:r['source_admin']);rids=duplicates(rr,lambda r:r['range_admin']);pids=duplicates(pp,lambda r:r['report_id'])
    out=[]
    for k in sorted(set(sg)|set(rg)|set(pg)):
        s,r,p=sg[k],rg[k],pg[k];valid=False;duration=None;den=compared=matched=0;uncertain=False;items=[]
        try:
            require(k)
            if len(s)!=1:raise ValueError()
            q=s[0];require(q['revision'],q['source_admin'],q['evidence'])
            if q['source_admin'] in sids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            duration=number(q['source_duration_ms'],1);floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        a=group(r,lambda x:x['segment']);b=group(p,lambda x:x['segment'])
        for sk in sorted(set(a)|set(b)):
            x,y=a[sk],b[sk];status='hold_invalid';calculated=reported=diff=None
            if x:
                if k and sk:den+=1
                else:uncertain=True
            try:
                require(sk)
                if not valid:status='hold_source'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['range_admin'],z['evidence'])
                    if z['range_admin'] in rids or z['evidence'] in refs or z['revision']!=q['revision'] or not floor<=stamp(z['observed_at'])<=now:raise ValueError()
                    lo,hi=number(z['in_ms']),number(z['out_ms'])
                    if lo>=hi:status='hold_nonpositive_or_reversed'
                    elif hi>duration:status='hold_outside_source'
                    elif not y:status='missing_report'
                    else:
                        v=y[0];require(v['report_id'],v['evidence'])
                        if v['report_id'] in pids or v['evidence'] in refs or v['revision']!=q['revision'] or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        reported=number(v['reported_duration_ms']);calculated=hi-lo;diff=reported-calculated;compared+=1
                        status='matched' if diff==0 else 'variance'
                        if diff==0:matched+=1
            except (ValueError,OverflowError):pass
            items.append({'segment':sk,'calculated_ms':calculated,'reported_ms':reported,'difference_ms':diff,'status':status})
        out.append({'clip':k,'source_duration_ms':duration,'required_segments':den,'compared':compared,'matched':matched,'coverage':fmt(Decimal(compared)/den) if den and not uncertain else None,'segments':items,'status':'aligned' if valid and den>0 and not uncertain and matched==den and all(x['status']=='matched' for x in items) else 'hold_or_variance'})
    return {'sources':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
