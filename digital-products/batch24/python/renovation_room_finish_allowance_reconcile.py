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
TITLE = 'Renovation Room Finish Allowance Reconcile'
INPUTS = ['rooms', 'required', 'observations']

def cents(s):
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,2})?",s):raise ValueError()
    n=Decimal(s)
    if n>1000000000:raise ValueError()
    return int(n*100)
def run(rooms,required,observations,now):
    aa=rows(rooms,"project room revision currency complete_inventory expected_line_count room_admin evidence_from snapshot_at evidence")
    rr=rows(required,"project room revision currency line_key allowance_amount line_admin snapshot_at evidence")
    oo=rows(observations,"project room revision currency line_key chosen_amount observation_id observed_at evidence")
    key=lambda r:(r['project'],r['room']);ag=group(aa,key);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(aa+rr+oo,lambda r:r['evidence']);aids=duplicates(aa,lambda r:r['room_admin']);rids=duplicates(rr,lambda r:r['line_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    out=[]
    for k in sorted(set(ag)|set(rg)|set(og)):
        a,r,o=ag[k],rg[k],og[k];valid=False;currency=None;expected_count=None;den=compared=0;uncertain=False;allowance_total=chosen_total=0;items=[]
        try:
            require(*k)
            if len(a)!=1:raise ValueError()
            q=a[0];require(q['revision'],q['currency'],q['room_admin'],q['evidence'])
            if q['room_admin'] in aids or q['evidence'] in refs or q['complete_inventory']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
            currency=q['currency'];expected_count=number(q['expected_line_count'],1);floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        b=group(r,lambda x:x['line_key']);c=group(o,lambda x:x['line_key'])
        for lk in sorted(set(b)|set(c)):
            x,y=b[lk],c[lk];status='hold_invalid';allowance=chosen=diff=None
            if x:
                if all(k) and lk:den+=1
                else:uncertain=True
            try:
                require(lk)
                if not valid:status='hold_room'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['line_admin'],z['evidence'])
                    if z['line_admin'] in rids or z['evidence'] in refs or z['revision']!=q['revision'] or z['currency']!=currency or stamp(z['snapshot_at'])!=now:raise ValueError()
                    allowance=cents(z['allowance_amount'])
                    if not y:status='missing_chosen'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or v['revision']!=q['revision'] or v['currency']!=currency or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        chosen=cents(v['chosen_amount']);diff=chosen-allowance;allowance_total+=allowance;chosen_total+=chosen;compared+=1;status='compared'
            except (ValueError,OverflowError,InvalidOperation):pass
            items.append({'line_key':lk,'allowance_cents':allowance,'chosen_cents':chosen,'chosen_minus_allowance_cents':diff,'status':status})
        complete=valid and den==expected_count and den>0 and not uncertain and den==compared and all(x['status']=='compared' for x in items)
        out.append({'project':k[0],'room':k[1],'currency_alias':currency,'declared_line_count':expected_count,'known_keys':den,'compared':compared,'coverage':fmt(Decimal(compared)/den) if den and not uncertain else None,'allowance_total_cents':allowance_total if complete else None,'chosen_total_cents':chosen_total if complete else None,'difference_cents':chosen_total-allowance_total if complete else None,'lines':items,'status':'complete_comparison' if complete else 'hold_incomplete'})
    return {'rooms':out,**summary([r['status'] for r in out],{'complete_comparison'})}

if __name__ == "__main__": main()
