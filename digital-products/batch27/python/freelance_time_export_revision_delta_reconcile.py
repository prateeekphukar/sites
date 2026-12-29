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
TITLE = 'Freelance Time Export Revision Delta Reconcile'
INPUTS = ['records', 'segments', 'adjustments']

def minute(x):return number(x,0,2880)
def signed(x):
    if not re.fullmatch(r"[+-]?[0-9]{1,4}",x):raise ValueError()
    n=int(x)
    if not -2880<=n<=2880:raise ValueError()
    return n
def run(records,segments,adjustments,now):
    rr=rows(records,"record_alias project old_revision current_revision original_minutes original_receipt replacement_state expected_segments complete_inventory void_evidence record_admin evidence_from snapshot_at evidence")
    ss=rows(segments,"record_alias project revision segment_id minutes observation_id observed_at evidence")
    aa=rows(adjustments,"record_alias project old_revision current_revision adjustment_minutes adjustment_id observed_at evidence")
    key=lambda r:(r['record_alias'],r['project']);rg=group(rr,key);sg=group(ss,key);ag=group(aa,key)
    refs=duplicates(rr+ss+aa,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['record_admin']);sids=duplicates(ss,lambda r:r['observation_id']);aids=duplicates(aa,lambda r:r['adjustment_id']);seg_ids=duplicates(ss,lambda r:(*key(r),r['segment_id']))
    stable_ids=duplicates(rr,lambda r:r['record_alias']);original_ids=duplicates(rr,lambda r:r['original_receipt']);void_ids=duplicates([r for r in rr if r['void_evidence']],lambda r:r['void_evidence'])
    originals={r['original_receipt'] for r in rr};voids={r['void_evidence'] for r in rr if r['void_evidence']}
    general={r['evidence'] for r in rr+ss+aa}|{r['record_admin'] for r in rr}|{r['observation_id'] for r in ss}|{r['adjustment_id'] for r in aa}
    collisions=(originals&voids)|((originals|voids)&general)
    out=[]
    for k in sorted(set(rg)|set(sg)|set(ag)):
        r,s,a=rg[k],sg[k],ag[k];status='hold_invalid';expected=None;original=current=delta=adjustment=None
        try:
            require(*k)
            if len(r)!=1:status='hold_missing_or_duplicate_record'
            else:
                q=r[0];expected=number(q['expected_segments'],0,50);require(q['old_revision'],q['current_revision'],q['original_receipt'],q['record_admin'],q['evidence'])
                if q['record_admin'] in rids or q['record_alias'] in stable_ids or q['original_receipt'] in original_ids or q['original_receipt'] in collisions or q['evidence'] in refs or q['old_revision']==q['current_revision'] or q['complete_inventory']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                original=minute(q['original_minutes'])
                if q['replacement_state']=='void':
                    if expected!=0 or s or not q['void_evidence'] or q['void_evidence'] in void_ids or q['void_evidence'] in collisions:raise ValueError()
                elif q['replacement_state']=='replacement':
                    if expected<1 or q['void_evidence']:raise ValueError()
                else:raise ValueError()
                if len(s)!=expected:status='hold_incomplete_segments'
                else:
                    total=0
                    for x in s:
                        require(x['segment_id'],x['observation_id'],x['evidence'])
                        if (*k,x['segment_id']) in seg_ids or x['observation_id'] in sids or x['evidence'] in refs or x['revision']!=q['current_revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                        total+=minute(x['minutes'])
                    if total>2880:raise ValueError()
                    current=total;delta=current-original
                    if len(a)!=1:status='hold_missing_or_duplicate_adjustment'
                    else:
                        x=a[0];require(x['adjustment_id'],x['evidence'])
                        if x['adjustment_id'] in aids or x['evidence'] in refs or x['old_revision']!=q['old_revision'] or x['current_revision']!=q['current_revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                        adjustment=signed(x['adjustment_minutes']);status='aligned' if adjustment==delta else 'hold_adjustment_sign_or_amount'
        except (ValueError,OverflowError):pass
        out.append({'record_alias':k[0],'project':k[1],'expected_segments':expected,'original_minutes':original,'replacement_minutes':current,'delta_minutes':delta,'recorded_adjustment':adjustment,'status':status})
    return {'records':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
