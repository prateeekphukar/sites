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
TITLE = 'Craft Market Booth Session Assignment Audit'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"event layout_revision session slot vendor_alias slot_capacity slot_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"event layout_revision session slot vendor_alias state observation_id observed_at evidence")
    key=lambda r:(r['event'],r['session'],r['slot']);vendor=lambda r:(r['event'],r['session'],r['vendor_alias'])
    rg=group(rr,key);og=group(oo,key)
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['slot_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    versions={k:{r['layout_revision'] for r in g} for k,g in group(rr,lambda r:r['event']).items()}
    expected_vendors=duplicates(rr,vendor);assigned_vendors=duplicates([r for r in oo if r['state']=='assigned'],vendor)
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
                q=r[0];require(q['layout_revision'],q['vendor_alias'],q['slot_admin'],q['evidence'])
                if q['slot_admin'] in rids or q['evidence'] in refs or len(versions[k[0]])!=1 or number(q['slot_capacity'],1)!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                if vendor(q) in expected_vendors:status='hold_competing_expected_vendor'
                elif not o:status='missing_observation'
                else:
                    x=o[0];require(x['vendor_alias'],x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or x['layout_revision']!=q['layout_revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    if x['state']=='assigned' and vendor(x) in assigned_vendors:status='hold_competing_observed_vendor'
                    elif x['vendor_alias']!=q['vendor_alias']:status='hold_vendor_mismatch'
                    elif x['state'] not in {'assigned','unassigned','withdrawn'}:status='hold_unknown_state'
                    else:
                        state=x['state'];recorded+=1;status='matched_assigned' if state=='assigned' else 'recorded_'+state
                        if state=='assigned':matched+=1
        except (ValueError,OverflowError):pass
        out.append({'event':k[0],'session':k[1],'slot':k[2],'recorded_state':state,'status':status})
    return {'slots':out,'required_slots':den,'recorded':recorded,'matched_assigned':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or not den else []),{'matched_assigned'})}

if __name__ == "__main__": main()
