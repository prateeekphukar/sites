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
TITLE = 'Manuscript Cross Reference Target Coverage Audit'
INPUTS = ['targets', 'required', 'observations']

def run(targets,required,observations,now):
    tt=rows(targets,"project revision target_id target_type target_revision target_admin snapshot_at evidence")
    rr=rows(required,"project revision occurrence expected_target_id expected_target_type expected_target_revision required baseline_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"project revision occurrence resolved_target_id resolved_target_type resolved_target_revision observation_id observed_at evidence")
    tkey=lambda r:(r['project'],r['target_id']);key=lambda r:(r['project'],r['occurrence'])
    tg=group(tt,tkey);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(tt+rr+oo,lambda r:r['evidence']);tids=duplicates(tt,lambda r:r['target_admin']);rids=duplicates(rr,lambda r:r['baseline_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    versions={k:{r['revision'] for r in g} for k,g in group(tt+rr,lambda r:r['project']).items()}
    types={'figure','table','section'};valid_targets={};held_targets=[]
    for k,g in sorted(tg.items()):
        try:
            require(*k)
            if len(g)!=1:raise ValueError()
            q=g[0];require(q['revision'],q['target_revision'],q['target_admin'],q['evidence'])
            if q['target_admin'] in tids or q['evidence'] in refs or q['target_type'] not in types or len(versions[k[0]])!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
            valid_targets[k]=(q['revision'],q['target_type'],q['target_revision'])
        except (ValueError,OverflowError):held_targets.append(list(k))
    den=matched=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];req=None;status='hold_invalid'
        if r:
            flags={x['required'] for x in r}
            if flags=={'yes'} and all(k):req=True;den+=1
            elif flags=={'no'} and all(k):req=False
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['revision'],q['expected_target_id'],q['expected_target_revision'],q['baseline_admin'],q['evidence'])
                if q['baseline_admin'] in rids or q['evidence'] in refs or req is None or len(versions[k[0]])!=1 or q['expected_target_type'] not in types or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                want=(q['revision'],q['expected_target_type'],q['expected_target_revision'])
                if valid_targets.get((k[0],q['expected_target_id']))!=want:status='hold_expected_target_unresolved'
                elif not o:status='missing_required' if req else 'optional_not_recorded'
                else:
                    x=o[0];require(x['observation_id'],x['evidence'],x['resolved_target_id'],x['resolved_target_revision'])
                    if x['observation_id'] in oids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    got=(x['revision'],x['resolved_target_type'],x['resolved_target_revision'])
                    if valid_targets.get((k[0],x['resolved_target_id']))!=got:status='hold_observed_target_unresolved'
                    elif x['resolved_target_id']!=q['expected_target_id'] or got!=want:status='hold_target_mismatch'
                    else:
                        status='matched'
                        if req:matched+=1
        except (ValueError,OverflowError):pass
        out.append({'project':k[0],'occurrence':k[1],'required':req,'status':status})
    return {'occurrences':out,'held_targets':held_targets,'required':den,'matched':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,**summary([x['status'] for x in out]+['hold_target_definition']*len(held_targets)+(['hold_denominator'] if uncertain or not den else []),{'matched','optional_not_recorded'})}

if __name__ == "__main__": main()
