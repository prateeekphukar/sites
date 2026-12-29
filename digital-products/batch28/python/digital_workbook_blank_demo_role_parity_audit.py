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
TITLE = 'Digital Workbook Blank Demo Role Parity Audit'
INPUTS = ['required', 'blank', 'demo']

def run(required,blank,demo,now):
    rr=rows(required,"release version worksheet field role expected_token baseline_admin evidence_from snapshot_at evidence")
    fields="release version worksheet field role state token observation_id observed_at evidence"
    bb=rows(blank,fields);dd=rows(demo,fields)
    key=lambda r:(r['release'],r['worksheet'],r['field']);rg=group(rr,key);bg=group(bb,key);dg=group(dd,key)
    refs=duplicates(rr+bb+dd,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['baseline_admin']);oids=duplicates(bb+dd,lambda r:r['observation_id'])
    versions={k:{r['version'] for r in g} for k,g in group(rr,lambda r:r['release']).items()}
    den=matched=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(bg)|set(dg)):
        r,b,d=rg[k],bg[k],dg[k];status='hold_invalid';role=None
        if r:
            if all(k):den+=1
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(b)>1 or len(d)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['version'],q['role'],q['baseline_admin'],q['evidence'])
                if q['baseline_admin'] in rids or q['evidence'] in refs or len(versions[k[0]])!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                role=q['role'];floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                if role in {'INPUT_EMPTY','INPUT_SAMPLE'}:
                    if q['expected_token']:raise ValueError()
                elif role in {'FIXED','LABEL','FORMULA'}:require(q['expected_token'])
                else:raise ValueError()
                if not b or not d:status='missing_pair_record'
                else:
                    x,y=b[0],d[0]
                    for z in [x,y]:
                        require(z['observation_id'],z['evidence'])
                        if z['observation_id'] in oids or z['evidence'] in refs or z['version']!=q['version'] or z['role']!=role or not floor<=stamp(z['observed_at'])<=now:raise ValueError()
                    if role in {'INPUT_EMPTY','INPUT_SAMPLE'}:
                        if x['state']=='SAMPLE':status='hold_blank_sample_leak'
                        elif x['state']!='EMPTY' or x['token'] or y['token']:status='hold_input_state_mismatch'
                        elif (role=='INPUT_SAMPLE' and y['state']!='SAMPLE') or (role=='INPUT_EMPTY' and y['state'] not in {'EMPTY','SAMPLE'}):status='hold_demo_state_mismatch'
                        else:status='matched_pair';matched+=1
                    elif x['state']!=role or y['state']!=role or x['token']!=q['expected_token'] or y['token']!=q['expected_token']:status='hold_structural_parity_mismatch'
                    else:status='matched_pair';matched+=1
        except (ValueError,OverflowError):pass
        out.append({'release':k[0],'worksheet':k[1],'field':k[2],'role':role,'status':status})
    return {'fields':out,'required':den,'matched_pairs':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,**summary([x['status'] for x in out]+(['hold_denominator'] if uncertain or not den else []),{'matched_pair'})}

if __name__ == "__main__": main()
