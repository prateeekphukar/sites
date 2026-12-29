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
TITLE = 'Genealogy Assertion Variant Review Evidence'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"question field revision assertion_id value_alias root_alias locator assertion_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"question field revision assertion_id value_alias root_alias locator state review_receipt observation_id observed_at evidence")
    key=lambda r:(r['question'],r['field']);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['assertion_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    receipts=duplicates([r for r in oo if r['review_receipt']],lambda r:r['review_receipt'])
    collisions={r['review_receipt'] for r in oo if r['review_receipt']}&({r['evidence'] for r in rr+oo}|{r['observation_id'] for r in oo}|{r['assertion_admin'] for r in rr})
    out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];versions={x['revision'] for x in r};a=group(r,lambda x:x['assertion_id']);b=group(o,lambda x:x['assertion_id'])
        den=reviewed=recorded=0;uncertain=False;variants=defaultdict(list);declared_variants=defaultdict(list);items=[]
        for ak in sorted(set(a)|set(b)):
            x,y=a[ak],b[ak];status='hold_invalid';value=None;declared_value=x[0]['value_alias'] if len(x)==1 and all(k) and ak and x[0]['value_alias'] else None
            for v in sorted({z['value_alias'] for z in x if all(k) and ak and z['value_alias']}):declared_variants[v].append(ak)
            if x:
                if all(k) and ak:den+=1
                else:uncertain=True
            try:
                require(*k,ak)
                if len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    q=x[0];require(q['revision'],q['value_alias'],q['root_alias'],q['locator'],q['assertion_admin'],q['evidence'])
                    if q['assertion_admin'] in rids or q['evidence'] in refs or len(versions)!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                    floor=stamp(q['evidence_from'])
                    if floor>now:raise ValueError()
                    if not y:status='missing_review_record'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        if any(v[f]!=q[f] for f in ['revision','value_alias','root_alias','locator']):status='hold_review_link_mismatch'
                        elif v['state']=='REVIEWED':
                            require(v['review_receipt'])
                            if v['review_receipt'] in receipts or v['review_receipt'] in collisions:raise ValueError()
                            value=v['value_alias'];variants[value].append(ak);recorded+=1;reviewed+=1;status='recorded_reviewed'
                        elif v['state']=='OPEN' and not v['review_receipt']:
                            value=v['value_alias'];variants[value].append(ak);recorded+=1;status='recorded_open'
                        else:status='hold_state_receipt_conflict'
            except (ValueError,OverflowError):pass
            items.append({'assertion_id':ak,'declared_value':declared_value,'observed_value':value,'status':status})
        conflict=len(variants)>1
        complete=den>0 and not uncertain and reviewed==den and all(x['status']=='recorded_reviewed' for x in items)
        state='conflict_retained' if conflict else 'documented_single_variant' if complete else 'hold_review_incomplete'
        out.append({'question':k[0],'field':k[1],'required':den,'recorded':recorded,'reviewed':reviewed,'review_coverage':fmt(Decimal(reviewed)/den) if den and not uncertain else None,'distinct_observed_values':len(variants),'declared_variant_groups':[{'value_alias':v,'assertions':sorted(ids)} for v,ids in sorted(declared_variants.items())],'declared_conflict':len(declared_variants)>1,'variant_groups':[{'value_alias':v,'assertions':sorted(aids)} for v,aids in sorted(variants.items())],'conflict':conflict,'all_required_reviewed':complete,'assertions':items,'status':state})
    return {'fields':out,**summary([x['status'] for x in out],{'documented_single_variant'})}

if __name__ == "__main__": main()
