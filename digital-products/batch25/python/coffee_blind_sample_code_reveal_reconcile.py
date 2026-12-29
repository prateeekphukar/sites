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
TITLE = 'Coffee Blind Sample Code Reveal Reconcile'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"session key_version round blind_code sample_alias code_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"session key_version round blind_code reveal_state revealed_alias observation_id observed_at evidence")
    key=lambda r:(r['session'],r['round'],r['blind_code'])
    rg=group(rr,key);og=group(oo,key);refs=duplicates(rr+oo,lambda r:r['evidence'])
    rids=duplicates(rr,lambda r:r['code_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    versions={k:{r['key_version'] for r in g} for k,g in group(rr,lambda r:(r['session'],r['round'])).items()}
    expected_aliases=duplicates(rr,lambda r:(r['session'],r['round'],r['sample_alias']))
    observed_aliases=duplicates([r for r in oo if r['reveal_state']=='revealed' and r['revealed_alias']],lambda r:(r['session'],r['round'],r['revealed_alias']))
    den=matched=recorded=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];status='hold_invalid';state=None
        if r:
            if all(k):den+=1
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['key_version'],q['sample_alias'],q['code_admin'],q['evidence'])
                if q['code_admin'] in rids or q['evidence'] in refs or len(versions[k[:2]])!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                if (*k[:2],q['sample_alias']) in expected_aliases:status='hold_competing_expected_alias'
                elif not o:status='missing_observation'
                else:
                    x=o[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or x['key_version']!=q['key_version'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    if x['reveal_state']=='unrevealed' and not x['revealed_alias']:
                        state='unrevealed';status='recorded_unrevealed';recorded+=1
                    elif x['reveal_state']=='revealed':
                        require(x['revealed_alias'])
                        if (*k[:2],x['revealed_alias']) in observed_aliases:status='hold_competing_revealed_alias'
                        else:
                            state='revealed';recorded+=1;status='matched' if x['revealed_alias']==q['sample_alias'] else 'hold_alias_mismatch'
                            if status=='matched':matched+=1
                    else:status='hold_reveal_state_conflict'
        except (ValueError,OverflowError):pass
        out.append({'session':k[0],'round':k[1],'blind_code':k[2],'recorded_state':state,'status':status})
    return {'codes':out,'required':den,'recorded':recorded,'matched':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,**summary([x['status'] for x in out]+(['hold_denominator'] if uncertain or not den else []),{'matched'})}

if __name__ == "__main__": main()
