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
TITLE = 'Gradebook Category Weight Allocation Audit'
INPUTS = ['required', 'observations']

def bp(s):
    if not re.fullmatch(r"[0-9]{1,3}(?:\.[0-9]{1,2})?",s):raise ValueError()
    n=Decimal(s)
    if not 0<=n<=100:raise ValueError()
    return int(n*100)
def run(required,observations,now):
    rr=rows(required,"configuration revision category required expected_percent baseline_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"configuration revision category observed_percent observation_id observed_at evidence")
    key=lambda r:r['configuration'];rg=group(rr,key);og=group(oo,key)
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['baseline_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];versions={x['revision'] for x in r};den=matched=0;uncertain=False;items=[];total=0
        a=group(r,lambda x:x['category']);b=group(o,lambda x:x['category'])
        for ck in sorted(set(a)|set(b)):
            x,y=a[ck],b[ck];req=None;status='hold_invalid';expected=observed=None
            if x:
                flags={z['required'] for z in x}
                if flags=={'yes'} and k and ck:req=True;den+=1
                elif flags=={'no'} and k and ck:req=False
                else:uncertain=True
            try:
                require(k,ck)
                if len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    q=x[0];require(q['revision'],q['baseline_admin'],q['evidence'])
                    if q['baseline_admin'] in rids or q['evidence'] in refs or req is None or len(versions)!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                    expected=bp(q['expected_percent']);floor=stamp(q['evidence_from'])
                    if floor>now:raise ValueError()
                    if not y:status='missing_required' if req else 'optional_not_recorded'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or v['revision']!=q['revision'] or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        observed=bp(v['observed_percent'])
                        if expected!=observed:status='hold_weight_mismatch'
                        else:
                            status='matched'
                            if req:matched+=1;total+=observed
            except (ValueError,OverflowError,InvalidOperation):pass
            items.append({'category':ck,'required':req,'expected_bp':expected,'observed_bp':observed,'status':status})
        complete=den>0 and not uncertain and matched==den and all(x['status'] in {'matched','optional_not_recorded'} for x in items)
        gap=total-10000 if complete else None
        out.append({'configuration':k,'required_categories':den,'matched':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,'required_total_bp':total if complete else None,'gap_from_10000_bp':gap,'categories':items,'status':'aligned' if complete and gap==0 else 'variance' if complete else 'hold_incomplete'})
    return {'configurations':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
