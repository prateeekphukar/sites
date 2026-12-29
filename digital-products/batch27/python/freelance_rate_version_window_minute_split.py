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
TITLE = 'Freelance Rate Version Window Minute Split'
INPUTS = ['sessions', 'windows', 'breakdown', 'totals']

def minute(x):return number(x,0,2880)
def run(sessions,windows,breakdown,totals,now):
    ss=rows(sessions,"session client project revision start_min end_min session_admin evidence_from snapshot_at evidence")
    ww=rows(windows,"session client project revision rate_version start_min end_min points_per_minute window_id observed_at evidence")
    bb=rows(breakdown,"session client project revision rate_version recorded_minutes recorded_points breakdown_id observed_at evidence")
    tt=rows(totals,"session client project revision recorded_total total_id observed_at evidence")
    key=lambda r:(r['session'],r['client'],r['project']);sg=group(ss,key);wg=group(ww,key);bg=group(bb,key);tg=group(tt,key)
    refs=duplicates(ss+ww+bb+tt,lambda r:r['evidence']);sids=duplicates(ss,lambda r:r['session_admin']);wids=duplicates(ww,lambda r:r['window_id']);bids=duplicates(bb,lambda r:r['breakdown_id']);tids=duplicates(tt,lambda r:r['total_id'])
    out=[]
    for k in sorted(set(sg)|set(wg)|set(bg)|set(tg)):
        s,w,b,t=sg[k],wg[k],bg[k],tg[k];status='hold_invalid';duration=covered=gap=overlap=total=None;reported_total=None;items=[]
        try:
            require(*k)
            if len(s)!=1 or len(w)!=2:status='hold_missing_or_duplicate_version_windows'
            else:
                q=s[0];require(q['revision'],q['session_admin'],q['evidence'])
                if q['session_admin'] in sids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                a,z=minute(q['start_min']),minute(q['end_min'])
                if a>=z:raise ValueError()
                duration=z-a;versions={};depth=Counter()
                for x in w:
                    require(x['rate_version'],x['window_id'],x['evidence'])
                    if x['window_id'] in wids or x['evidence'] in refs or x['revision']!=q['revision'] or x['rate_version'] in versions or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    lo,hi=minute(x['start_min']),minute(x['end_min'])
                    if lo>=hi:raise ValueError()
                    pts=number(x['points_per_minute'],0,1000000)
                    span=range(max(a,lo),min(z,hi));depth.update(span)
                    versions[x['rate_version']]=(len(span),pts)
                covered=sum(depth[n]>0 for n in range(a,z));gap=duration-covered;overlap=sum(depth[n]>1 for n in range(a,z))
                items=[{'rate_version':v,'clipped_minutes':n,'points_per_minute':p,'contribution_points':n*p if gap==overlap==0 else None} for v,(n,p) in sorted(versions.items())]
                if gap or overlap:status='hold_gap_or_overlap'
                else:
                    total=sum(x['contribution_points'] for x in items)
                    if not b and not t:status='computed_unrecorded'
                    elif len(b)!=len(versions) or len(t)!=1:status='hold_incomplete_report'
                    else:
                        by_v=group(b,lambda r:r['rate_version'])
                        if set(by_v)!=set(versions) or any(len(g)!=1 for g in by_v.values()):status='hold_report_version_keys'
                        else:
                            mismatched=False
                            for v,g in sorted(by_v.items()):
                                x=g[0];require(x['breakdown_id'],x['evidence'])
                                if x['breakdown_id'] in bids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                                n,p=versions[v]
                                if minute(x['recorded_minutes'])!=n or number(x['recorded_points'],0,2880000000)!=n*p:mismatched=True
                            x=t[0];require(x['total_id'],x['evidence'])
                            if x['total_id'] in tids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                            reported_total=number(x['recorded_total'],0,2880000000)
                            status='aligned' if not mismatched and reported_total==total else 'hold_report_mismatch'
        except (ValueError,OverflowError):pass
        out.append({'session':k[0],'client':k[1],'project':k[2],'session_minutes':duration,'covered_minutes':covered,'gap_minutes':gap,'overlap_minutes':overlap,'versions':items,'total_points':total,'recorded_total':reported_total,'status':status})
    return {'sessions':out,**summary([r['status'] for r in out],{'aligned','computed_unrecorded'})}

if __name__ == "__main__": main()
