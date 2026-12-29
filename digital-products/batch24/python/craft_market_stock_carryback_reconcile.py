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
TITLE = 'Craft Market Stock Carryback Reconcile'
INPUTS = ['stock', 'dispositions']

def run(stock,dispositions,now):
    ss=rows(stock,"event revision sku opening_brought restock closing_carryback complete_log no_dispositions_affirmed stock_admin evidence_from snapshot_at evidence")
    dd=rows(dispositions,"event revision sku disposition_id category count observation_id observed_at evidence")
    key=lambda r:(r['event'],r['sku']);sg=group(ss,key);dg=group(dd,key)
    refs=duplicates(ss+dd,lambda r:r['evidence']);sids=duplicates(ss,lambda r:r['stock_admin']);oids=duplicates(dd,lambda r:r['observation_id']);dids=duplicates(dd,lambda r:(r['event'],r['sku'],r['disposition_id']))
    versions={k:{r['revision'] for r in g} for k,g in group(ss,lambda r:r['event']).items()}
    out=[]
    for k in sorted(set(sg)|set(dg)):
        s,d=sg[k],dg[k];opening=restock=closing=disposed=calculated=diff=None;status='hold_invalid';by_category={}
        try:
            require(*k)
            if len(s)!=1:status='hold_missing_or_duplicate_stock_line'
            else:
                q=s[0];require(q['revision'],q['stock_admin'],q['evidence'])
                if q['stock_admin'] in sids or q['evidence'] in refs or len(versions[k[0]])!=1 or q['complete_log']!='yes' or q['no_dispositions_affirmed'] not in {'yes','no'} or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                opening=number(q['opening_brought']);restock=number(q['restock']);closing=number(q['closing_carryback'])
                if (not d and q['no_dispositions_affirmed']!='yes') or (d and q['no_dispositions_affirmed']=='yes'):status='hold_zero_affirmation_conflict'
                else:
                    cat=Counter()
                    for x in d:
                        require(x['disposition_id'],x['observation_id'],x['evidence'])
                        if (*k,x['disposition_id']) in dids or x['observation_id'] in oids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now or x['category'] not in {'sold','donated','damaged','other'}:raise ValueError()
                        cat[x['category']]+=number(x['count'])
                    disposed=sum(cat.values());by_category=dict(sorted(cat.items()))
                    if disposed>opening+restock:status='hold_excess_dispositions'
                    else:
                        calculated=opening+restock-disposed;diff=calculated-closing;status='aligned' if diff==0 else 'variance'
        except (ValueError,OverflowError):pass
        out.append({'event':k[0],'sku':k[1],'opening_brought':opening,'restock':restock,'closing_carryback':closing,'recorded_dispositions':disposed,'recorded_by_category':by_category,'calculated_carryback':calculated,'difference':diff,'status':status})
    return {'stock_lines':out,**summary([r['status'] for r in out],{'aligned'})}

if __name__ == "__main__": main()
