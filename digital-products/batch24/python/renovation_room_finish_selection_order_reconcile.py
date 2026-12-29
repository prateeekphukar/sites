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
TITLE = 'Renovation Room Finish Selection Order Reconcile'
INPUTS = ['required', 'observations']

def qty(s,unit):
    if unit=='count':return Decimal(number(s))
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,6})?",s):raise ValueError()
    n=Decimal(s)
    if n>1000000000:raise ValueError()
    return n
def run(required,observations,now):
    rr=rows(required,"project room revision sample_id finish_alias unit ordered_qty required baseline_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"project room revision sample_id finish_alias unit observed_qty state observation_id observed_at evidence")
    key=lambda r:(r['project'],r['room'],r['sample_id']);rg=group(rr,key);og=group(oo,key)
    versions={k:{r['revision'] for r in g} for k,g in group(rr,lambda r:(r['project'],r['room'])).items()}
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['baseline_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    den=matched=recorded=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];req=None;status='hold_invalid';expected=observed=None;unit=None
        if r:
            flags={x['required'] for x in r}
            if flags=={'yes'} and all(k):req=True;den+=1
            elif flags=={'no'} and all(k):req=False
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['revision'],q['finish_alias'],q['unit'],q['baseline_admin'],q['evidence'])
                if q['baseline_admin'] in rids or q['evidence'] in refs or req is None or len(versions[k[:2]])!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                unit=q['unit'];expected=qty(q['ordered_qty'],unit)
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                if not o:status='missing_required' if req else 'optional_not_recorded'
                else:
                    x=o[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or any(x[f]!=q[f] for f in ['revision','finish_alias','unit']) or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    if x['state']=='confirmed':
                        observed=qty(x['observed_qty'],unit);status='matched' if observed==expected else 'hold_quantity_mismatch'
                        if req:
                            recorded+=1
                            if status=='matched':matched+=1
                    elif x['state'] in {'not_ordered','canceled'}:
                        if x['observed_qty']!='':observed=qty(x['observed_qty'],unit)
                        status='recorded_'+x['state']
                        if req:recorded+=1
                    else:status='hold_unknown_state'
        except (ValueError,OverflowError,InvalidOperation):pass
        out.append({'project':k[0],'room':k[1],'sample_id':k[2],'required':req,'unit':unit,'expected_qty':fmt(expected) if expected is not None else None,'observed_qty':fmt(observed) if observed is not None else None,'status':status})
    return {'selections':out,'required':den,'recorded':recorded,'matched':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,**summary([x['status'] for x in out]+(['hold_denominator'] if uncertain or not den else []),{'matched','optional_not_recorded'})}

if __name__ == "__main__": main()
