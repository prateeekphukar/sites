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
TITLE = 'Library Physical Copy Loan Interval Audit'
INPUTS = ['copies', 'loans']

from datetime import date,timedelta
def day(s):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}",s):raise ValueError()
    return date.fromisoformat(s)
def interval(r,cutoff):
    a=day(r['checkout_date'])
    if a>cutoff:raise ValueError()
    if r['state']=='returned':
        b=day(r['return_date'])
        if not a<=b<=cutoff:raise ValueError()
    elif r['state']=='active':
        if r['return_date']:raise ValueError()
        b=cutoff+timedelta(days=1)
    else:raise ValueError()
    return a,b
def run(copies,loans,now):
    cc=rows(copies,"library copy_alias revision cutoff_date copy_admin snapshot_at evidence")
    ll=rows(loans,"library copy_alias revision loan_id checkout_date return_date state loan_admin recorded_at evidence")
    key=lambda r:(r['library'],r['copy_alias']);cg=group(cc,key);lg=group(ll,key)
    refs=duplicates(cc+ll,lambda r:r['evidence']);cids=duplicates(cc,lambda r:r['copy_admin']);aids=duplicates(ll,lambda r:r['loan_admin']);lids=duplicates(ll,lambda r:(r['library'],r['loan_id']))
    out=[]
    for k in sorted(set(cg)|set(lg)):
        c,l=cg[k],lg[k];valid=False;cutoff=None;den=recorded=0;uncertain=False;reports=[];ranges=[]
        try:
            require(*k)
            if len(c)!=1:raise ValueError()
            q=c[0];require(q['revision'],q['copy_admin'],q['evidence'])
            if q['copy_admin'] in cids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
            cutoff=day(q['cutoff_date']);cutoff+timedelta(days=1);valid=True
        except (ValueError,OverflowError):pass
        g=group(l,lambda x:x['loan_id'])
        # Assess overlaps of plausible declared intervals even when admin evidence is missing.
        if valid:
            for lk,records in g.items():
                for r in records:
                    try:
                        if r['revision']!=q['revision']:raise ValueError()
                        a,b=interval(r,cutoff)
                        ranges.append((lk,a,b))
                    except (ValueError,OverflowError):pass
        pairs=set()
        for i,(lk,a,b) in enumerate(ranges):
            for rk,x,y in ranges[i+1:]:
                if lk!=rk and max(a,x)<min(b,y):pairs.add(tuple(sorted((lk,rk))))
        blocked={x for pair in pairs for x in pair}
        for lk in sorted(g):
            records=g[lk];state=None;start=end=None;status='hold_invalid'
            if all(k) and lk:den+=1
            else:uncertain=True
            try:
                require(lk)
                if not valid:status='hold_copy'
                elif len(records)!=1:status='hold_duplicate_loan'
                elif lk in blocked:status='hold_overlapping_loan'
                else:
                    r=records[0];require(r['loan_admin'],r['evidence'])
                    if (k[0],lk) in lids or r['loan_admin'] in aids or r['evidence'] in refs or r['revision']!=q['revision'] or stamp(r['recorded_at'])>now:raise ValueError()
                    a,b=interval(r,cutoff);start=a.isoformat();end=b.isoformat();state=r['state'];recorded+=1;status='recorded_'+state
            except (ValueError,OverflowError):pass
            reports.append({'loan_id':lk,'state':state,'interval_start':start,'interval_end_exclusive':end,'status':status})
        complete=valid and den>0 and not uncertain and den==recorded and not pairs
        out.append({'library':k[0],'copy_alias':k[1],'local_cutoff_date':cutoff.isoformat() if cutoff is not None else None,'required_loans':den,'recorded_intervals':recorded,'coverage':fmt(Decimal(recorded)/den) if den and not uncertain else None,'overlap_pairs':[list(x) for x in sorted(pairs)],'loans':reports,'status':'documented_intervals' if complete else 'hold_incomplete_or_overlap'})
    return {'copies':out,**summary([x['status'] for x in out],{'documented_intervals'})}

if __name__ == "__main__": main()
