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
TITLE = 'Manuscript Chapter Revision Word Count Reconcile'
INPUTS = ['projects', 'required', 'observations']

def seqkey(r):
    try:return (r['project'],number(r['sequence'],1))
    except ValueError:return (r['project'],None)
def run(projects,required,observations,now):
    pp=rows(projects,"project revision complete_inventory expected_chapters project_admin evidence_from snapshot_at evidence")
    rr=rows(required,"project revision chapter sequence planned_words chapter_admin snapshot_at evidence")
    oo=rows(observations,"project revision chapter sequence actual_words observation_id observed_at evidence")
    key=lambda r:r['project'];pg=group(pp,key);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(pp+rr+oo,lambda r:r['evidence']);pids=duplicates(pp,lambda r:r['project_admin']);rids=duplicates(rr,lambda r:r['chapter_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    planned_seq=duplicates(rr,seqkey);observed_seq=duplicates(oo,seqkey)
    out=[]
    for k in sorted(set(pg)|set(rg)|set(og)):
        p,r,o=pg[k],rg[k],og[k];valid=False;expected_count=None;den=compared=0;uncertain=False;plan_total=actual_total=0;items=[]
        try:
            require(k)
            if len(p)!=1:raise ValueError()
            q=p[0];require(q['revision'],q['project_admin'],q['evidence'])
            if q['project_admin'] in pids or q['evidence'] in refs or q['complete_inventory']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
            expected_count=number(q['expected_chapters'],1);floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        a=group(r,lambda x:x['chapter']);b=group(o,lambda x:x['chapter'])
        for ck in sorted(set(a)|set(b)):
            x,y=a[ck],b[ck];status='hold_invalid';seq=plan=actual=diff=None
            if x:
                if k and ck:den+=1
                else:uncertain=True
            try:
                require(ck)
                if not valid:status='hold_project'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['chapter_admin'],z['evidence'])
                    if z['chapter_admin'] in rids or z['evidence'] in refs or z['revision']!=q['revision'] or stamp(z['snapshot_at'])!=now:raise ValueError()
                    seq=number(z['sequence'],1);plan=number(z['planned_words'])
                    if seqkey(z) in planned_seq:status='hold_duplicate_expected_sequence'
                    elif not y:status='missing_observation'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or v['revision']!=q['revision'] or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        obs_seq=number(v['sequence'],1)
                        if seqkey(v) in observed_seq:status='hold_duplicate_observed_sequence'
                        elif obs_seq!=seq:status='hold_sequence_mismatch'
                        else:
                            actual=number(v['actual_words']);diff=actual-plan;compared+=1;plan_total+=plan;actual_total+=actual;status='compared'
            except (ValueError,OverflowError):pass
            items.append({'chapter':ck,'sequence':seq,'planned_words':plan,'actual_words':actual,'difference_words':diff,'status':status})
        complete=valid and den==expected_count and den>0 and not uncertain and den==compared and all(x['status']=='compared' for x in items)
        out.append({'project':k,'expected_chapters':expected_count,'known_keys':den,'compared':compared,'coverage':fmt(Decimal(compared)/den) if den and not uncertain else None,'planned_total':plan_total if complete else None,'actual_total':actual_total if complete else None,'difference_total':actual_total-plan_total if complete else None,'chapters':items,'status':'complete_comparison' if complete else 'hold_incomplete'})
    return {'projects':out,**summary([r['status'] for r in out],{'complete_comparison'})}

if __name__ == "__main__": main()
