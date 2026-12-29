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
TITLE = 'Freelance Retainer Carry Cohort Expiry Cap'
INPUTS = ['periods', 'cohorts', 'usage']

def minute(x):return number(x,0,2880)
def day(x):return number(x,0,3650)
def run(periods,cohorts,usage,now):
    pp=rows(periods,"scenario period revision cutoff_day carry_cap fresh_minutes expected_cohorts complete_cohorts no_cohorts_affirmed consumption_rule policy_receipt period_admin evidence_from snapshot_at evidence")
    cc=rows(cohorts,"scenario period revision cohort remainder_minutes expiry_day priority cohort_id observed_at evidence")
    uu=rows(usage,"scenario period revision used_minutes usage_id observed_at evidence")
    key=lambda r:(r['scenario'],r['period']);pg=group(pp,key);cg=group(cc,key);ug=group(uu,key)
    refs=duplicates(pp+cc+uu,lambda r:r['evidence']);pids=duplicates(pp,lambda r:r['period_admin']);cids=duplicates(cc,lambda r:r['cohort_id']);uids=duplicates(uu,lambda r:r['usage_id']);aliases=duplicates(cc,lambda r:(*key(r),r['cohort']))
    policy_receipts=duplicates(pp,lambda r:r['policy_receipt']);role_collision={r['policy_receipt'] for r in pp}&({r['evidence'] for r in pp+cc+uu}|{r['period_admin'] for r in pp}|{r['cohort_id'] for r in cc}|{r['usage_id'] for r in uu})
    out=[]
    for k in sorted(set(pg)|set(cg)|set(ug)):
        p,c,u=pg[k],cg[k],ug[k];status='hold_invalid';expected=None;eligible=expired=excluded=accepted=fresh=used=carry_used=fresh_used=remaining=overage=None;items=[]
        try:
            require(*k)
            if len(p)!=1:status='hold_missing_or_duplicate_period'
            else:
                q=p[0];expected=number(q['expected_cohorts'],0,50);require(q['revision'],q['policy_receipt'],q['period_admin'],q['evidence'])
                if q['period_admin'] in pids or q['policy_receipt'] in policy_receipts or q['policy_receipt'] in role_collision or q['evidence'] in refs or q['complete_cohorts']!='yes' or q['no_cohorts_affirmed'] not in {'yes','no'} or q['consumption_rule']!='carry_before_fresh' or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from']);cutoff=day(q['cutoff_day']);cap=minute(q['carry_cap']);f=minute(q['fresh_minutes'])
                if floor>now:raise ValueError()
                if len(c)!=expected or (expected==0)!=(q['no_cohorts_affirmed']=='yes') or len(u)!=1:status='hold_incomplete_cohorts_or_usage'
                else:
                    ordered=[];priorities=set()
                    for x in c:
                        require(x['cohort'],x['cohort_id'],x['evidence'])
                        if (*k,x['cohort']) in aliases or x['cohort_id'] in cids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                        priority=number(x['priority'],1,50)
                        if priority in priorities:raise ValueError()
                        priorities.add(priority);ordered.append((priority,x['cohort'],minute(x['remainder_minutes']),day(x['expiry_day'])))
                    v=u[0];require(v['usage_id'],v['evidence'])
                    if v['usage_id'] in uids or v['evidence'] in refs or v['revision']!=q['revision'] or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                    used=minute(v['used_minutes']);fresh=f;eligible=expired=excluded=accepted=carry_used=0;cap_left=cap;usage_left=used
                    for priority,alias,n,expiry in sorted(ordered):
                        ex=n if expiry<=cutoff else 0;el=n-ex;take=min(el,cap_left);cap_left-=take;spent=min(take,usage_left);usage_left-=spent
                        eligible+=el;expired+=ex;excluded+=el-take;accepted+=take;carry_used+=spent
                        items.append({'cohort':alias,'priority':priority,'expiry_day':expiry,'prior_remainder':n,'expired':ex,'eligible':el,'cap_excluded':el-take,'carry_accepted':take,'used':spent,'remaining':take-spent})
                    fresh_used=min(fresh,usage_left);overage=usage_left-fresh_used;remaining=accepted-carry_used+fresh-fresh_used;status='documented_allocation'
        except (ValueError,OverflowError):pass
        out.append({'scenario':k[0],'period':k[1],'expected_cohorts':expected,'eligible_prior':eligible,'expired':expired,'cap_excluded':excluded,'carry_accepted':accepted,'fresh':fresh,'usage':used,'carry_used':carry_used,'fresh_used':fresh_used,'remaining':remaining,'overage':overage,'cohorts':items,'status':status})
    return {'periods':out,**summary([r['status'] for r in out],{'documented_allocation'})}

if __name__ == "__main__": main()
