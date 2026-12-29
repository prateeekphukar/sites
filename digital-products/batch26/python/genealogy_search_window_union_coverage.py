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
TITLE = 'Genealogy Search Window Union Coverage'
INPUTS = ['windows', 'attempts']

def run(windows,attempts,now):
    ww=rows(windows,"question collection query_variant start_year end_year window_admin evidence_from snapshot_at evidence")
    aa=rows(attempts,"question collection query_variant attempt_id receipt_id searched_start searched_end outcome observed_at evidence")
    key=lambda r:(r['question'],r['collection'],r['query_variant']);wg=group(ww,key);ag=group(aa,key)
    refs=duplicates(ww+aa,lambda r:r['evidence']);wids=duplicates(ww,lambda r:r['window_admin']);aids=duplicates(aa,lambda r:r['attempt_id']);receipts=duplicates(aa,lambda r:r['receipt_id'])
    out=[]
    for k in sorted(set(wg)|set(ag)):
        w,a=wg[k],ag[k];valid=False;start=end=den=None;records=[];completed=Counter();inaccessible=Counter();items=[]
        try:
            require(*k)
            if len(w)!=1:raise ValueError()
            q=w[0];start=number(q['start_year'],1800,2100);end=number(q['end_year'],1800,2100)
            if start>end or end-start+1>50:raise ValueError()
            den=end-start+1
            require(q['window_admin'],q['evidence'])
            if q['window_admin'] in wids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        for x in a:
            status='hold_invalid'
            try:
                require(x['attempt_id'],x['receipt_id'],x['evidence'])
                if not valid:status='hold_window'
                elif x['attempt_id'] in aids or x['receipt_id'] in receipts or x['evidence'] in refs or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                elif x['outcome'] not in {'FOUND','NO_RESULT','INACCESSIBLE'}:status='hold_unknown_outcome'
                else:
                    lo,hi=number(x['searched_start'],1800,2100),number(x['searched_end'],1800,2100)
                    if lo>hi:status='hold_reversed'
                    elif lo<start or hi>end:status='hold_outside_window'
                    elif x['outcome']=='INACCESSIBLE':
                        status='recorded_inaccessible'
                        for yr in range(lo,hi+1):inaccessible[yr]+=1
                    else:
                        status='recorded_completed'
                        for yr in range(lo,hi+1):completed[yr]+=1
            except (ValueError,OverflowError):pass
            records.append({'attempt_id':x['attempt_id'],'status':status})
        covered=gaps=only_inaccessible=no_attempt=overlap=None
        if den is not None:
            if valid:
                covered=gaps=only_inaccessible=no_attempt=overlap=0
                for yr in range(start,end+1):
                    c,inc=completed[yr],inaccessible[yr]
                    if c:covered+=1;overlap+=int(c>1);state='covered'
                    elif inc:gaps+=1;only_inaccessible+=1;state='inaccessible_only'
                    else:gaps+=1;no_attempt+=1;state='uncovered_no_valid_attempt'
                    items.append({'year':yr,'completed_attempt_count':c,'inaccessible_attempt_count':inc,'status':state})
            else:items=[{'year':yr,'completed_attempt_count':None,'inaccessible_attempt_count':None,'status':'hold_window'} for yr in range(start,end+1)]
        complete=valid and covered==den and all(x['status'] in {'recorded_completed','recorded_inaccessible'} for x in records)
        out.append({'question':k[0],'collection':k[1],'query_variant':k[2],'required_years':den,'covered_union':covered,'gap_count':gaps,'inaccessible_only':only_inaccessible,'uncovered_no_valid_attempt':no_attempt,'overlap_completed_years':overlap,'years':items,'attempts':records,'status':'documented_window' if complete else 'hold_incomplete'})
    return {'windows':out,**summary([r['status'] for r in out],{'documented_window'})}

if __name__ == "__main__": main()
