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
TITLE = 'Library Renewal Due Date Chain Audit'
INPUTS = ['loans', 'required', 'observations']

from datetime import date
def day(s):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}",s):raise ValueError()
    return date.fromisoformat(s)
def run(loans,required,observations,now):
    ll=rows(loans,"library copy_alias loan_id revision opening_due reported_final_due complete_chain no_renewals_affirmed loan_admin evidence_from snapshot_at evidence")
    rr=rows(required,"library copy_alias loan_id revision attempt_id position attempt_admin snapshot_at evidence")
    oo=rows(observations,"library copy_alias loan_id revision attempt_id state prior_due new_due observation_id observed_at evidence")
    key=lambda r:(r['library'],r['copy_alias'],r['loan_id']);lg=group(ll,key);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(ll+rr+oo,lambda r:r['evidence']);lids=duplicates(ll,lambda r:r['loan_admin']);rids=duplicates(rr,lambda r:r['attempt_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    scope_loans=duplicates(ll,lambda r:(r['library'],r['loan_id']))
    out=[]
    for k in sorted(set(lg)|set(rg)|set(og)):
        l,r,o=lg[k],rg[k],og[k];valid=False;opening=reported=None;no_events=None;den=coherent=0;uncertain=False;items=[];positions={};facts={}
        try:
            require(*k)
            if len(l)!=1:raise ValueError()
            q=l[0];require(q['revision'],q['loan_admin'],q['evidence'])
            if q['loan_admin'] in lids or q['evidence'] in refs or (k[0],k[2]) in scope_loans or q['complete_chain']!='yes' or q['no_renewals_affirmed'] not in {'yes','no'} or stamp(q['snapshot_at'])!=now:raise ValueError()
            opening=day(q['opening_due']);reported=day(q['reported_final_due']);floor=stamp(q['evidence_from']);no_events=q['no_renewals_affirmed']
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        a=group(r,lambda x:x['attempt_id']);b=group(o,lambda x:x['attempt_id'])
        for ak in sorted(set(a)|set(b)):
            x,y=a[ak],b[ak];status='hold_invalid';pos=None
            if x:
                if all(k) and ak:den+=1
                else:uncertain=True
                try:
                    if len(x)!=1:raise ValueError()
                    pos=number(x[0]['position'],1);positions[ak]=pos
                except (ValueError,OverflowError):pass
            try:
                require(ak)
                if not valid:status='hold_loan'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['attempt_admin'],z['evidence'])
                    if z['attempt_admin'] in rids or z['evidence'] in refs or z['revision']!=q['revision'] or pos is None or stamp(z['snapshot_at'])!=now:raise ValueError()
                    if not y:status='missing_observation'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or v['revision']!=q['revision']:raise ValueError()
                        at=stamp(v['observed_at'])
                        if not floor<=at<=now:status='hold_stale_or_future_evidence'
                        else:
                            prior=day(v['prior_due']);state=v['state']
                            if state=='approved':
                                new=day(v['new_due'])
                                if new<=prior:raise ValueError()
                            elif state in {'denied','pending'}:
                                if v['new_due']:raise ValueError()
                                new=prior
                            else:raise ValueError()
                            facts[ak]=(at,prior,new,state);status='recorded_candidate'
            except (ValueError,OverflowError):pass
            items.append({'attempt_id':ak,'position':pos,'status':status})
        ordered=sorted(items,key=lambda x:(x['position'] is None,x['position'] or 0,x['attempt_id']))
        order_ok=not uncertain and len(positions)==den and sorted(positions.values())==list(range(1,den+1)) and len(items)==den
        affirmation_ok=valid and ((not items and no_events=='yes') or (bool(items) and no_events=='no'))
        effective=opening;previous_time=None;chain_ok=valid and order_ok and affirmation_ok
        if chain_ok:
            for item in ordered:
                ak=item['attempt_id']
                if not chain_ok:
                    if item['status']=='recorded_candidate':item['status']='hold_prior_chain'
                    continue
                if item['status']!='recorded_candidate':chain_ok=False;continue
                at,prior,new,state=facts[ak]
                if prior!=effective or (previous_time is not None and at<=previous_time):
                    item['status']='hold_prior_or_order_mismatch';chain_ok=False
                else:
                    effective=new;previous_time=at;coherent+=1;item['status']='recorded_'+state
        else:
            for item in items:
                if item['status']=='recorded_candidate':item['status']='hold_order_or_affirmation'
        complete=chain_ok and coherent==den
        out.append({'library':k[0],'copy_alias':k[1],'loan_id':k[2],'opening_due':opening.isoformat() if opening else None,'reported_final_due':reported.isoformat() if reported else None,'required_attempts':den,'coherent_attempts':coherent,'calculated_final_due':effective.isoformat() if complete else None,'attempts':items,'status':'aligned' if complete and effective==reported else 'variance' if complete else 'hold_incomplete_or_chain'})
    return {'loans':out,**summary([x['status'] for x in out],{'aligned'})}

if __name__ == "__main__": main()
