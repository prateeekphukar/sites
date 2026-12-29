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
TITLE = 'Collectible Card Set Variant Copy Coverage'
INPUTS = ['sets', 'required', 'copies']

def run(sets,required,copies,now):
    ss=rows(sets,"set_alias revision set_admin evidence_from snapshot_at evidence")
    rr=rows(required,"set_alias revision base_card variant target_count required zero_owned_affirmed variant_admin snapshot_at evidence")
    cc=rows(copies,"set_alias revision base_card variant copy_id ownership observed_at evidence")
    scope=lambda r:r['set_alias'];sg=group(ss,scope);rg=group(rr,scope);cg=group(cc,scope)
    refs=duplicates(ss+rr+cc,lambda r:r['evidence']);sids=duplicates(ss,lambda r:r['set_admin']);rids=duplicates(rr,lambda r:r['variant_admin']);cids=duplicates(cc,lambda r:r['copy_id'])
    out=[]
    for k in sorted(set(sg)|set(rg)|set(cg)):
        s,r,c=sg[k],rg[k],cg[k];valid=False;den=met=0;uncertain=False;items=[]
        try:
            require(k)
            if len(s)!=1:raise ValueError()
            q=s[0];require(q['revision'],q['set_admin'],q['evidence'])
            if q['set_admin'] in sids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        pair=lambda x:(x['base_card'],x['variant'])
        a=group(r,pair);b=group(c,pair)
        for pk in sorted(set(a)|set(b)):
            x,y=a[pk],b[pk];req=None;status='hold_invalid';target=owned=shortfall=None
            if x:
                flags={z['required'] for z in x}
                if flags=={'yes'} and k and all(pk):req=True;den+=1
                elif flags=={'no'} and k and all(pk):req=False
                else:uncertain=True
            try:
                require(*pk)
                if not valid:status='hold_set'
                elif len(x)!=1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];target=number(z['target_count'],1);require(z['variant_admin'],z['evidence'])
                    if z['variant_admin'] in rids or z['evidence'] in refs or z['revision']!=q['revision'] or pk[1] not in {'plain','variant_A','variant_B'} or req is None or z['zero_owned_affirmed'] not in {'yes','no'} or stamp(z['snapshot_at'])!=now:raise ValueError()
                    n=0
                    for v in y:
                        require(v['copy_id'],v['evidence'])
                        if v['copy_id'] in cids or v['evidence'] in refs or v['revision']!=q['revision'] or not floor<=stamp(v['observed_at'])<=now or v['ownership'] not in {'owned','borrowed','wishlist','not_owned'}:raise ValueError()
                        if v['ownership']=='owned':n+=1
                    if (n==0 and z['zero_owned_affirmed']!='yes') or (n>0 and z['zero_owned_affirmed']=='yes'):status='hold_zero_affirmation_conflict'
                    else:
                        owned=n;shortfall=max(0,target-n);status='target_covered' if n>=target else 'recorded_shortfall'
                        if req and n>=target:met+=1
            except (ValueError,OverflowError):pass
            items.append({'base_card':pk[0],'variant':pk[1],'required':req,'target_count':target,'owned_count':owned,'shortfall':shortfall,'status':status})
        complete=valid and den>0 and not uncertain and met==den and all(x['status']=='target_covered' or (x['required'] is False and x['status']=='recorded_shortfall') for x in items)
        out.append({'set_alias':k,'required_pairs':den,'covered_pairs':met,'coverage':fmt(Decimal(met)/den) if den and not uncertain else None,'variants':items,'status':'aligned' if complete else 'hold_or_shortfall'})
    return {'sets':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
