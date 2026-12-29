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
TITLE = 'Assessment Rubric Criterion Record Coverage'
INPUTS = ['required', 'observations']

def point(s,positive=False):
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,2})?",s):raise ValueError()
    n=Decimal(s)
    if n>1000000000 or (positive and n==0):raise ValueError()
    return n
def run(required,observations,now):
    rr=rows(required,"exercise rubric_revision criterion required max_points exemption_allowed baseline_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"exercise rubric_revision criterion state score observation_id observed_at evidence")
    key=lambda r:r['exercise'];rg=group(rr,key);og=group(oo,key)
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['baseline_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];versions={x['rubric_revision'] for x in r};den=recorded=0;uncertain=False;items=[];score_total=maximum_total=Decimal(0)
        a=group(r,lambda x:x['criterion']);b=group(o,lambda x:x['criterion'])
        for ck in sorted(set(a)|set(b)):
            x,y=a[ck],b[ck];req=None;status='hold_invalid';score=maximum=None
            if x:
                flags={z['required'] for z in x}
                if flags=={'yes'} and k and ck:req=True;den+=1
                elif flags=={'no'} and k and ck:req=False
                else:uncertain=True
            try:
                require(k,ck)
                if len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    q=x[0];require(q['rubric_revision'],q['baseline_admin'],q['evidence'])
                    if q['baseline_admin'] in rids or q['evidence'] in refs or req is None or len(versions)!=1 or q['exemption_allowed'] not in {'yes','no'} or stamp(q['snapshot_at'])!=now:raise ValueError()
                    maximum=point(q['max_points'],True);floor=stamp(q['evidence_from'])
                    if floor>now:raise ValueError()
                    if not y:status='missing_required' if req else 'optional_not_recorded'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or v['rubric_revision']!=q['rubric_revision'] or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        if v['state']=='recorded':
                            n=point(v['score'])
                            if n>maximum:status='hold_score_out_of_range'
                            else:
                                score=n;status='recorded_score'
                                if req:recorded+=1;score_total+=n;maximum_total+=maximum
                        elif v['state']=='not_scored' and not v['score']:status='recorded_not_scored'
                        elif v['state']=='exempt' and not v['score'] and q['exemption_allowed']=='yes':status='recorded_exempt'
                        else:status='hold_state_conflict'
            except (ValueError,OverflowError,InvalidOperation):pass
            items.append({'criterion':ck,'required':req,'max_points':fmt(maximum) if maximum is not None else None,'recorded_score':fmt(score) if score is not None else None,'status':status})
        complete=den>0 and not uncertain and den==recorded and all(x['status']=='recorded_score' or (x['required'] is False and x['status'] in {'optional_not_recorded','recorded_not_scored','recorded_exempt'}) for x in items)
        out.append({'exercise':k,'required_criteria':den,'recorded_scores':recorded,'coverage':fmt(Decimal(recorded)/den) if den and not uncertain else None,'recorded_points_sum':fmt(score_total) if complete else None,'required_maximum_sum':fmt(maximum_total) if complete else None,'criteria':items,'status':'complete_arithmetic' if complete else 'hold_incomplete'})
    return {'exercises':out,**summary([r['status'] for r in out],{'complete_arithmetic'})}

if __name__ == "__main__": main()
