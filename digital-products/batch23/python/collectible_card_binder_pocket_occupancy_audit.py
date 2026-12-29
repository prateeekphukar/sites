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
TITLE = 'Collectible Card Binder Pocket Occupancy Audit'
INPUTS = ['binders', 'required', 'observations']

def coord(r):
    try:return (0,number(r['page'],1),number(r['pocket'],1))
    except ValueError:return (1,r['page'],r['pocket'])
def run(binders,required,observations,now):
    bb=rows(binders,"collection binder revision pages pockets_per_page binder_admin evidence_from snapshot_at evidence")
    rr=rows(required,"collection binder revision page pocket copy_alias required pocket_admin snapshot_at evidence")
    oo=rows(observations,"collection binder revision page pocket state copy_alias observation_id observed_at evidence")
    key=lambda r:(r['collection'],r['binder']);bg=group(bb,key);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(bb+rr+oo,lambda r:r['evidence']);bids=duplicates(bb,lambda r:r['binder_admin']);rids=duplicates(rr,lambda r:r['pocket_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    copykey=lambda r:(r['collection'],r['copy_alias'])
    expected_copies=duplicates(rr,copykey);observed_copies=duplicates([r for r in oo if r['copy_alias']],copykey)
    out=[]
    for k in sorted(set(bg)|set(rg)|set(og)):
        b,r,o=bg[k],rg[k],og[k];valid=False;pages=pockets=None;den=matched=recorded=0;uncertain=False;items=[]
        try:
            require(*k)
            if len(b)!=1:raise ValueError()
            q=b[0];require(q['revision'],q['binder_admin'],q['evidence'])
            if q['binder_admin'] in bids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            pages=number(q['pages'],1);pockets=number(q['pockets_per_page'],1);floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        a=group(r,coord);c=group(o,coord)
        for pos in sorted(set(a)|set(c)):
            x,y=a[pos],c[pos];req=None;status='hold_invalid';state=None
            if x:
                flags={z['required'] for z in x}
                if flags=={'yes'} and pos[0]==0 and all(k):req=True;den+=1
                elif flags=={'no'} and pos[0]==0 and all(k):req=False
                else:uncertain=True
            try:
                if pos[0]!=0:status='hold_invalid_coordinate'
                elif not valid:status='hold_binder'
                elif pos[1]>pages or pos[2]>pockets:status='hold_out_of_range'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['copy_alias'],z['pocket_admin'],z['evidence'])
                    if z['pocket_admin'] in rids or z['evidence'] in refs or z['revision']!=q['revision'] or copykey(z) in expected_copies or req is None or stamp(z['snapshot_at'])!=now:raise ValueError()
                    if not y:status='missing_required' if req else 'optional_not_recorded'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or v['revision']!=q['revision'] or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        if v['state']=='empty' and not v['copy_alias']:state='empty';status='recorded_empty'
                        elif v['state']=='occupied':
                            require(v['copy_alias'])
                            if copykey(v) in observed_copies:status='hold_duplicate_copy'
                            else:
                                state='occupied';status='matched' if v['copy_alias']==z['copy_alias'] else 'hold_copy_mismatch'
                        else:status='hold_state_conflict'
                        if req and state is not None:
                            recorded+=1
                            if status=='matched':matched+=1
            except (ValueError,OverflowError):pass
            items.append({'page':pos[1],'pocket':pos[2],'required':req,'recorded_state':state,'status':status})
        complete=valid and den>0 and not uncertain and matched==den and all(x['status'] in {'matched','optional_not_recorded'} for x in items)
        out.append({'collection':k[0],'binder':k[1],'pages':pages,'pockets_per_page':pockets,'required':den,'recorded':recorded,'matched':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,'pockets':items,'status':'aligned' if complete else 'hold_incomplete'})
    return {'binders':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
