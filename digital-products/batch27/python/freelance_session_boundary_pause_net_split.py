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
TITLE = 'Freelance Session Boundary Pause Net Split'
INPUTS = ['sessions', 'pauses', 'reported']

def minute(x):return number(x,0,2880)
def run(sessions,pauses,reported,now):
    ss=rows(sessions,"work_scope session revision start_min end_min boundary_min expected_pauses complete_pause_log no_pauses_affirmed session_admin evidence_from snapshot_at evidence")
    pp=rows(pauses,"work_scope session revision pause_id start_min end_min observation_id observed_at evidence")
    rr=rows(reported,"work_scope session revision reported_before reported_after report_id observed_at evidence")
    key=lambda r:(r['work_scope'],r['session']);sg=group(ss,key);pg=group(pp,key);rg=group(rr,key)
    refs=duplicates(ss+pp+rr,lambda r:r['evidence']);sids=duplicates(ss,lambda r:r['session_admin']);pids=duplicates(pp,lambda r:r['observation_id']);pause_ids=duplicates(pp,lambda r:(*key(r),r['pause_id']));rids=duplicates(rr,lambda r:r['report_id'])
    out=[]
    for k in sorted(set(sg)|set(pg)|set(rg)):
        s,p,r=sg[k],pg[k],rg[k];status='hold_invalid';expect=None;before=after=total=pause_before=pause_after=None;reported_before=reported_after=None;diff_before=diff_after=None
        try:
            require(*k)
            if len(s)!=1:status='hold_missing_or_duplicate_session'
            else:
                q=s[0];expect=number(q['expected_pauses'],0,50);require(q['revision'],q['session_admin'],q['evidence'])
                if q['session_admin'] in sids or q['evidence'] in refs or q['complete_pause_log']!='yes' or q['no_pauses_affirmed'] not in {'yes','no'} or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                a,b,c=minute(q['start_min']),minute(q['end_min']),minute(q['boundary_min'])
                if not a<c<b:raise ValueError()
                if len(p)!=expect or (expect==0)!=(q['no_pauses_affirmed']=='yes'):status='hold_pause_inventory'
                else:
                    union=set()
                    for x in p:
                        require(x['pause_id'],x['observation_id'],x['evidence'])
                        if (*k,x['pause_id']) in pause_ids or x['observation_id'] in pids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                        lo,hi=minute(x['start_min']),minute(x['end_min'])
                        if not a<=lo<hi<=b:raise ValueError()
                        union.update(range(lo,hi))
                    pause_before=sum(n<c for n in union);pause_after=len(union)-pause_before
                    before=c-a-pause_before;after=b-c-pause_after;total=before+after
                    if len(r)!=1:status='hold_missing_or_duplicate_report'
                    else:
                        x=r[0];require(x['report_id'],x['evidence'])
                        if x['report_id'] in rids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                        reported_before=minute(x['reported_before']);reported_after=minute(x['reported_after'])
                        diff_before=reported_before-before;diff_after=reported_after-after;status='aligned' if diff_before==diff_after==0 else 'hold_side_allocation_mismatch'
        except (ValueError,OverflowError):pass
        out.append({'work_scope':k[0],'session':k[1],'declared_pause_count':expect,'pause_union_before':pause_before,'pause_union_after':pause_after,'net_before':before,'net_after':after,'net_total':total,'reported_before':reported_before,'reported_after':reported_after,'difference_before':diff_before,'difference_after':diff_after,'status':status})
    return {'sessions':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
