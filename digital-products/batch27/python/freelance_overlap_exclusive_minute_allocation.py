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
TITLE = 'Freelance Overlap Exclusive Minute Allocation'
INPUTS = ['windows', 'sessions']

def minute(x):return number(x,0,2880)
def run(windows,sessions,now):
    ww=rows(windows,"work_alias period revision window_start window_end complete_pair window_admin evidence_from snapshot_at evidence")
    ss=rows(sessions,"work_alias period revision project session_id start_min end_min observed_at evidence")
    key=lambda r:(r['work_alias'],r['period']);wg=group(ww,key);sg=group(ss,key)
    refs=duplicates(ww+ss,lambda r:r['evidence']);wids=duplicates(ww,lambda r:r['window_admin']);sids=duplicates(ss,lambda r:r['session_id'])
    out=[]
    for k in sorted(set(wg)|set(sg)):
        w,s=wg[k],sg[k];status='hold_invalid';contested=union=total_exclusive=None;items=[]
        try:
            require(*k)
            if len(w)!=1 or len(s)!=2:status='hold_missing_or_duplicate_pair'
            else:
                q=w[0];require(q['revision'],q['window_admin'],q['evidence'])
                if q['window_admin'] in wids or q['evidence'] in refs or q['complete_pair']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                lo,hi=minute(q['window_start']),minute(q['window_end'])
                if lo>=hi:raise ValueError()
                records=[]
                for x in s:
                    require(x['project'],x['session_id'],x['evidence'])
                    if x['session_id'] in sids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    a,b=minute(x['start_min']),minute(x['end_min'])
                    if not lo<=a<b<=hi:raise ValueError()
                    records.append((x['project'],x['session_id'],a,b))
                if records[0][0]==records[1][0]:status='hold_same_project'
                else:
                    a,b=records
                    contested=max(0,min(a[3],b[3])-max(a[2],b[2]))
                    items=[{'project':x[0],'session_id':x[1],'duration':x[3]-x[2],'exclusive':x[3]-x[2]-contested} for x in sorted(records)]
                    total_exclusive=sum(x['exclusive'] for x in items);union=total_exclusive+contested;status='documented_pair'
        except (ValueError,OverflowError):pass
        out.append({'work_alias':k[0],'period':k[1],'sessions':items,'contested_minutes':contested,'exclusive_total':total_exclusive,'unique_union_minutes':union,'status':status})
    return {'windows':out,**summary([r['status'] for r in out],{'documented_pair'})}

if __name__ == "__main__": main()
