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
TITLE = 'Conference Abstract Version Decision Evidence Reconcile'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"event track abstract current_revision abstract_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"event track abstract observed_revision decision receipt_alias observation_id observed_at evidence")
    key=lambda r:(r['event'],r['track'],r['abstract'])
    rg=group(rr,key);og=group(oo,key);refs=duplicates(rr+oo,lambda r:r['evidence'])
    rids=duplicates(rr,lambda r:r['abstract_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    receipts=duplicates([r for r in oo if r['receipt_alias']],lambda r:r['receipt_alias'])
    abstracts=duplicates(rr,lambda r:(r['event'],r['abstract']));observed_abs=duplicates(oo,lambda r:(r['event'],r['abstract']))
    den=recorded=final=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];status='hold_invalid';decision=None
        if r:
            if all(k):den+=1
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['current_revision'],q['abstract_admin'],q['evidence'])
                if q['abstract_admin'] in rids or q['evidence'] in refs or (k[0],k[2]) in abstracts or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                if not o:status='missing_observation'
                else:
                    x=o[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or (k[0],k[2]) in observed_abs or x['observed_revision']!=q['current_revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    if x['decision'] in {'accepted','declined'}:
                        require(x['receipt_alias'])
                        if x['receipt_alias'] in receipts:raise ValueError()
                        decision=x['decision'];recorded+=1;final+=1;status='recorded_'+decision
                    elif x['decision']=='pending' and not x['receipt_alias']:
                        decision='pending';recorded+=1;status='recorded_pending'
                    else:status='hold_decision_receipt_conflict'
        except (ValueError,OverflowError):pass
        out.append({'event':k[0],'track':k[1],'abstract':k[2],'decision':decision,'status':status})
    return {'abstracts':out,'required':den,'recorded':recorded,'final_receipts':final,'record_coverage':fmt(Decimal(recorded)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or not den else []),{'recorded_accepted','recorded_declined','recorded_pending'})}

if __name__ == "__main__": main()
