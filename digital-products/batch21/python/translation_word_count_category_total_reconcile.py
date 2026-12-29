"""Peedeefff original, standalone offline evidence review; no side effects."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, getcontext, ROUND_HALF_EVEN
getcontext().prec=50
getcontext().rounding=ROUND_HALF_EVEN

def rows(path, fields):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames) or not set(fields.split()) <= set(reader.fieldnames):
            raise ValueError("missing or duplicate headers")
        data = list(reader)
        if any(None in r or any(v is None for v in r.values()) for r in data):
            raise ValueError("malformed CSV row")
        return [{k:v.strip() for k,v in r.items()} for r in data if any(v.strip() for v in r.values())]

def stamp(value):
    d = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if d.tzinfo is None or d.utcoffset() is None: raise ValueError("explicit timezone required")
    return d.astimezone(timezone.utc)

def number(value, minimum=0, maximum=1000000000):
    if not value or not value.isascii() or not value.isdigit() or len(value)>10: raise ValueError("integer required")
    n=int(value)
    if not minimum<=n<=maximum: raise ValueError("out of bounds")
    return n

def require(*fields):
    if not all(fields): raise ValueError("blank identifier/evidence")

def group(records, key):
    out=defaultdict(list)
    for r in records: out[key(r)].append(r)
    return out

def duplicates(records,key):
    return {k for k,v in group(records,key).items() if not k or len(v)>1}

def summary(statuses, good):
    counts=dict(sorted(Counter(statuses).items()))
    return {"counts":counts,"all_aligned":bool(statuses) and all(s in good for s in statuses)}

def main():
    p=argparse.ArgumentParser(description=TITLE)
    for name in INPUTS: p.add_argument(name)
    p.add_argument("--as-of",required=True,help="Explicit timezone-aware snapshot cutoff")
    a=p.parse_args()
    try: result=run(*(getattr(a,n) for n in INPUTS), stamp(a.as_of))
    except (ValueError, OSError, OverflowError, csv.Error, InvalidOperation):
        p.exit(2,"Invalid input: check CSV headers, cutoff timezone and values.\n")
    print(json.dumps(result,indent=2,sort_keys=True))

def quantity(value, positive=False):
    # Decimal input up to six fractional digits, no float or scientific notation.
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,6})?",value): raise ValueError("decimal quantity required")
    n=Decimal(value)
    if not 0<=n<=Decimal(1000000000) or (positive and n==0): raise ValueError("quantity out of bounds")
    return n

def fmt(n):
    # Fixed six fractional digits, half-even; zero remains numeric-looking string.
    return format(n.quantize(Decimal("0.000001")), "f")

TITLE = 'Translation Word Count Category Total Reconcile'
INPUTS = ['reports', 'required', 'observations']

CATEGORIES={'new','exact','fuzzy','repetition','other'}
def run(reports,required,observations,now):
    pp=rows(reports,"job document revision source_lang target_lang report_id reported_total complete_categories report_admin evidence_from snapshot_at evidence")
    rr=rows(required,"job document revision source_lang target_lang report_id category category_admin snapshot_at evidence")
    oo=rows(observations,"job document revision source_lang target_lang report_id category word_count observation_id observed_at evidence")
    key=lambda r:(r['job'],r['document']);pg=group(pp,key);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(pp+rr+oo,lambda r:r['evidence']);pids=duplicates(pp,lambda r:r['report_admin']);reportids=duplicates(pp,lambda r:r['report_id']);rids=duplicates(rr,lambda r:r['category_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    out=[]
    for k in sorted(set(pg)|set(rg)|set(og)):
        p,r,o=pg[k],rg[k],og[k];valid=False;declared=None;den=recorded=0;uncertain=False;subtotal=0;items=[]
        try:
            require(*k)
            if len(p)!=1:raise ValueError()
            q=p[0];require(q['revision'],q['source_lang'],q['target_lang'],q['report_id'],q['report_admin'],q['evidence'])
            if q['report_admin'] in pids or q['report_id'] in reportids or q['evidence'] in refs or q['complete_categories']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
            floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            declared=number(q['reported_total']);valid=True
        except (ValueError,OverflowError):pass
        a=group(r,lambda x:x['category']);b=group(o,lambda x:x['category'])
        for ck in sorted(set(a)|set(b)):
            x,y=a[ck],b[ck];status='hold_invalid';count=None
            if x:
                if all(k) and ck:den+=1
                else:uncertain=True
            try:
                require(ck)
                if not valid:status='hold_report'
                elif ck not in CATEGORIES:status='hold_unknown_category'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['category_admin'],z['evidence'])
                    fields=['revision','source_lang','target_lang','report_id']
                    if z['category_admin'] in rids or z['evidence'] in refs or any(z[f]!=q[f] for f in fields) or stamp(z['snapshot_at'])!=now:raise ValueError()
                    if not y:status='missing_category'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or any(v[f]!=q[f] for f in fields) or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        count=number(v['word_count']);subtotal+=count;recorded+=1;status='recorded'
            except (ValueError,OverflowError):pass
            items.append({'category':ck,'word_count':count,'status':status})
        complete=valid and den>0 and not uncertain and den==recorded and all(x['status']=='recorded' for x in items)
        diff=subtotal-declared if complete else None
        out.append({'job':k[0],'document':k[1],'reported_source_words':declared,'required_categories':den,'recorded_categories':recorded,'coverage':fmt(Decimal(recorded)/den) if den and not uncertain else None,'sum_words':subtotal if complete else None,'difference':diff,'categories':items,'status':'aligned' if complete and diff==0 else 'variance' if complete else 'hold_incomplete'})
    return {'reports':out,**summary([x['status'] for x in out],{'aligned'})}

if __name__ == "__main__": main()
