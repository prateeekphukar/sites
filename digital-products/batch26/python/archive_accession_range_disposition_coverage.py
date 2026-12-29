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
TITLE = 'Archive Accession Range Disposition Coverage'
INPUTS = ['registers', 'intervals']

def run(registers,intervals,now):
    rr=rows(registers,"register revision range_start range_end register_admin evidence_from snapshot_at evidence")
    ii=rows(intervals,"register revision record_id interval_start interval_end state recorded_at evidence")
    rg=group(rr,lambda r:r['register']);ig=group(ii,lambda r:r['register'])
    refs=duplicates(rr+ii,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['register_admin']);iids=duplicates(ii,lambda r:r['record_id'])
    out=[]
    for k in sorted(set(rg)|set(ig)):
        r,i=rg[k],ig[k];valid=False;start=end=den=None;records=[];covers=defaultdict(list)
        try:
            require(k)
            if len(r)!=1:raise ValueError()
            q=r[0];start=number(q['range_start'],1,50);end=number(q['range_end'],1,50)
            if start>end:raise ValueError()
            den=end-start+1
            require(q['revision'],q['register_admin'],q['evidence'])
            if q['register_admin'] in rids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        for x in i:
            status='hold_invalid'
            try:
                require(x['record_id'],x['evidence'])
                if not valid:status='hold_register'
                elif x['record_id'] in iids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['recorded_at'])<=now:raise ValueError()
                elif x['state'] not in {'issued','reserved','voided'}:status='hold_unknown_state'
                else:
                    a,b=number(x['interval_start'],1,50),number(x['interval_end'],1,50)
                    if a>b:status='hold_reversed'
                    elif a<start or b>end:status='hold_outside_range'
                    else:
                        status='valid_interval'
                        for n in range(a,b+1):covers[n].append(x['state'])
            except (ValueError,OverflowError):pass
            records.append({'record_id':x['record_id'],'status':status})
        items=[];union=single=gaps=overlaps=None
        if den is not None:
            if valid:
                union=single=gaps=overlaps=0
                for n in range(start,end+1):
                    states=covers[n];count=len(states)
                    union+=int(count>0);single+=int(count==1);gaps+=int(count==0);overlaps+=int(count>1)
                    items.append({'number':n,'covering_count':count,'states':sorted(states),'status':'gap' if count==0 else 'overlap' if count>1 else states[0]})
            else:
                items=[{'number':n,'covering_count':None,'states':[],'status':'hold_register'} for n in range(start,end+1)]
        complete=valid and single==den and all(x['status']=='valid_interval' for x in records)
        out.append({'register':k,'required_numbers':den,'union_covered':union,'single_covered':single,'gap_count':gaps,'overlap_count':overlaps,'numbers':items,'interval_records':records,'status':'documented_range' if complete else 'hold_incomplete_or_overlap'})
    return {'registers':out,**summary([x['status'] for x in out],{'documented_range'})}

if __name__ == "__main__": main()
