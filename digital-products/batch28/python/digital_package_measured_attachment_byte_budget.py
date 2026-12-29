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
TITLE = 'Digital Package Measured Attachment Byte Budget'
INPUTS = ['editions', 'required', 'observations']

def run(editions,required,observations,now):
    ee=rows(editions,"release edition version expected_slots max_attachment_count max_per_bytes max_total_bytes complete_manifest edition_admin evidence_from snapshot_at evidence")
    rr=rows(required,"release edition version slot raw_bytes slot_admin snapshot_at evidence")
    oo=rows(observations,"release edition version slot packed_bytes measurement_id observed_at evidence")
    key=lambda r:(r['release'],r['edition']);eg=group(ee,key);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(ee+rr+oo,lambda r:r['evidence']);eids=duplicates(ee,lambda r:r['edition_admin']);rids=duplicates(rr,lambda r:r['slot_admin']);oids=duplicates(oo,lambda r:r['measurement_id'])
    out=[]
    for k in sorted(set(eg)|set(rg)|set(og)):
        e,r,o=eg[k],rg[k],og[k];valid=False;expected=max_count=max_per=max_total=None;den=measured=0;uncertain=False;items=[];raw_sum=packed_sum=0;per_fail=0
        try:
            require(*k)
            if len(e)!=1:raise ValueError()
            q=e[0];expected=number(q['expected_slots'],1,500)
            require(q['version'],q['edition_admin'],q['evidence'])
            if q['edition_admin'] in eids or q['evidence'] in refs or q['complete_manifest']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
            max_count=number(q['max_attachment_count'],1,500);max_per=number(q['max_per_bytes'],1);max_total=number(q['max_total_bytes'],1)
            floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        a=group(r,lambda x:x['slot']);b=group(o,lambda x:x['slot'])
        for sk in sorted(set(a)|set(b)):
            x,y=a[sk],b[sk];status='hold_invalid';raw=packed=delta=headroom=None
            if x:
                if all(k) and sk:den+=1
                else:uncertain=True
            try:
                require(sk)
                if not valid:status='hold_edition'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['slot_admin'],z['evidence'])
                    if z['slot_admin'] in rids or z['evidence'] in refs or z['version']!=q['version'] or stamp(z['snapshot_at'])!=now:raise ValueError()
                    raw=number(z['raw_bytes'])
                    if not y:status='missing_measurement'
                    else:
                        v=y[0];require(v['measurement_id'],v['evidence'])
                        if v['measurement_id'] in oids or v['evidence'] in refs or v['version']!=q['version'] or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        packed=number(v['packed_bytes']);delta=packed-raw;headroom=max_per-packed
                        measured+=1;raw_sum+=raw;packed_sum+=packed;per_fail+=int(headroom<0);status='hold_slot_budget' if headroom<0 else 'measured'
            except (ValueError,OverflowError):pass
            items.append({'slot':sk,'raw_bytes':raw,'packed_bytes':packed,'packed_minus_raw':delta,'slot_headroom_bytes':headroom,'status':status})
        complete=valid and den==expected and den>0 and not uncertain and measured==den and all(x['status'] in {'measured','hold_slot_budget'} for x in items)
        count_ok=den<=max_count if complete else None;total_ok=packed_sum<=max_total if complete else None;per_ok=per_fail==0 if complete else None
        out.append({'release':k[0],'edition':k[1],'expected_slots':expected,'known_required_slots':den,'measured_slots':measured,'coverage':fmt(Decimal(measured)/den) if den and not uncertain else None,'raw_total_bytes':raw_sum if complete else None,'packed_total_bytes':packed_sum if complete else None,'packed_minus_raw_total':packed_sum-raw_sum if complete else None,'total_headroom_bytes':max_total-packed_sum if complete else None,'slots_over_budget':per_fail,'count_gate':count_ok,'per_slot_gate':per_ok,'total_gate':total_ok,'slots':items,'status':'within_declared_budgets' if complete and count_ok and total_ok and per_ok else 'hold_budgets_or_incomplete'})
    return {'editions':out,**summary([r['status'] for r in out],{'within_declared_budgets'})}

if __name__ == "__main__": main()
