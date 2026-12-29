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
TITLE = 'Coffee Replicate Score Record Coverage Audit'
INPUTS = ['sessions', 'required', 'observations']

def run(sessions,required,observations,now):
    ss=rows(sessions,"session rubric_version sample_alias expected_replicates complete_inventory sample_admin evidence_from snapshot_at evidence")
    rr=rows(required,"session rubric_version sample_alias replicate reviewer_alias replicate_admin snapshot_at evidence")
    oo=rows(observations,"session rubric_version sample_alias replicate reviewer_alias score observation_id observed_at evidence")
    key=lambda r:(r['session'],r['sample_alias']);sg=group(ss,key);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(ss+rr+oo,lambda r:r['evidence']);sids=duplicates(ss,lambda r:r['sample_admin']);rids=duplicates(rr,lambda r:r['replicate_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    versions={k:{r['rubric_version'] for r in g} for k,g in group(ss,lambda r:r['session']).items()}
    out=[]
    for k in sorted(set(sg)|set(rg)|set(og)):
        s,r,o=sg[k],rg[k],og[k];valid=False;expected_count=None;den=recorded=0;uncertain=False;score_sum=0;items=[]
        try:
            require(*k)
            if len(s)!=1:raise ValueError()
            q=s[0];require(q['rubric_version'],q['sample_admin'],q['evidence'])
            if q['sample_admin'] in sids or q['evidence'] in refs or len(versions[k[0]])!=1 or q['complete_inventory']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
            expected_count=number(q['expected_replicates'],1);floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        a=group(r,lambda x:x['replicate']);b=group(o,lambda x:x['replicate'])
        for rk in sorted(set(a)|set(b)):
            x,y=a[rk],b[rk];status='hold_invalid';score=None
            if x:
                if all(k) and rk:den+=1
                else:uncertain=True
            try:
                require(rk)
                if not valid:status='hold_inventory'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['reviewer_alias'],z['replicate_admin'],z['evidence'])
                    if z['replicate_admin'] in rids or z['evidence'] in refs or z['rubric_version']!=q['rubric_version'] or stamp(z['snapshot_at'])!=now:raise ValueError()
                    if not y:status='missing_observation'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'],v['reviewer_alias'])
                        if v['observation_id'] in oids or v['evidence'] in refs or v['rubric_version']!=q['rubric_version'] or v['reviewer_alias']!=z['reviewer_alias'] or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        score=number(v['score'],0,10);score_sum+=score;recorded+=1;status='recorded'
            except (ValueError,OverflowError):pass
            items.append({'replicate':rk,'score':score,'status':status})
        complete=valid and den==expected_count and den>0 and not uncertain and den==recorded and all(x['status']=='recorded' for x in items)
        out.append({'session':k[0],'sample_alias':k[1],'declared_replicates':expected_count,'known_keys':den,'recorded_valid':recorded,'coverage':fmt(Decimal(recorded)/den) if den and not uncertain else None,'mean_recorded_score':fmt(Decimal(score_sum)/recorded) if complete else None,'replicates':items,'status':'complete_arithmetic' if complete else 'hold_incomplete'})
    return {'samples':out,**summary([r['status'] for r in out],{'complete_arithmetic'})}

if __name__ == "__main__": main()
