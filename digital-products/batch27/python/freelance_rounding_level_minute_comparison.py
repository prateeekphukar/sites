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
TITLE = 'Freelance Rounding Level Minute Comparison'
INPUTS = ['groups', 'durations', 'reported']

def minute(x):return number(x,0,2880)
def ceiling(n,inc):return ((n+inc-1)//inc)*inc
def run(groups,durations,reported,now):
    gg=rows(groups,"client day policy_alias revision increment_minutes expected_sessions complete_list no_sessions_affirmed group_admin evidence_from snapshot_at evidence")
    dd=rows(durations,"client day policy_alias revision session_id duration_minutes observation_id observed_at evidence")
    rr=rows(reported,"client day policy_alias revision rule recorded_minutes report_id observed_at evidence")
    key=lambda r:(r['client'],r['day'],r['policy_alias']);ag=group(gg,key);dg=group(dd,key);rg=group(rr,key)
    refs=duplicates(gg+dd+rr,lambda r:r['evidence']);gids=duplicates(gg,lambda r:r['group_admin']);dids=duplicates(dd,lambda r:r['observation_id']);sids=duplicates(dd,lambda r:(*key(r),r['session_id']));rids=duplicates(rr,lambda r:r['report_id'])
    out=[]
    for k in sorted(set(ag)|set(dg)|set(rg)):
        g,d,r=ag[k],dg[k],rg[k];status='hold_invalid';inc=expected=None;exact=per=pooled=delta=None;rule=recorded=None
        try:
            require(*k)
            if len(g)!=1:status='hold_missing_or_duplicate_group'
            else:
                q=g[0];expected=number(q['expected_sessions'],0,50);require(q['revision'],q['group_admin'],q['evidence'])
                if q['group_admin'] in gids or q['evidence'] in refs or q['complete_list']!='yes' or q['no_sessions_affirmed'] not in {'yes','no'} or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from']);inc=number(q['increment_minutes'],1,60)
                if floor>now:raise ValueError()
                if len(d)!=expected or (expected==0)!=(q['no_sessions_affirmed']=='yes'):status='hold_incomplete_list'
                else:
                    values=[]
                    for x in d:
                        require(x['session_id'],x['observation_id'],x['evidence'])
                        if (*k,x['session_id']) in sids or x['observation_id'] in dids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                        values.append(minute(x['duration_minutes']))
                    e=sum(values);a=sum(ceiling(n,inc) for n in values);b=ceiling(e,inc)
                    if max(e,a,b)>2880:status='hold_group_limit'
                    else:
                        exact=e;per=a;pooled=b;delta=per-pooled
                        if not r:status='computed_unrecorded'
                        elif len(r)!=1:status='hold_duplicate_report'
                        else:
                            x=r[0];require(x['report_id'],x['evidence'])
                            if x['report_id'] in rids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now or x['rule'] not in {'per_session','pooled'}:raise ValueError()
                            rule=x['rule'];recorded=minute(x['recorded_minutes'])
                            status='aligned' if recorded==(per if rule=='per_session' else pooled) else 'hold_rounding_rule_mismatch'
        except (ValueError,OverflowError):pass
        out.append({'client':k[0],'day':k[1],'policy_alias':k[2],'increment_minutes':inc,'expected_sessions':expected,'exact_minutes':exact,'per_session_ceiling':per,'pooled_ceiling':pooled,'per_minus_pooled':delta,'recorded_rule':rule,'recorded_minutes':recorded,'status':status})
    return {'groups':out,**summary([x['status'] for x in out],{'aligned','computed_unrecorded'})}

if __name__ == "__main__": main()
