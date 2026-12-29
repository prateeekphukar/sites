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
    if not value or not value.isascii() or not value.isdigit() or len(value)>13:raise ValueError("integer required")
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

def evidence(row,cutoff,start):
    require(row["admin"],row["evidence"])
    if not start<=stamp(row["observed_at"])<=cutoff:raise ValueError("evidence window")
def contexts(path,fields,cutoff):
    return rows(path,fields)
def fraction(n,d):
    return {"numerator":n,"denominator":d,"floor_bps":n*10000//d if d else None}
def inventory(authority,records,cutoff):
    require(authority["scope"],authority["version"],authority["admin"],authority["evidence"])
    start=stamp(authority["from_at"])
    evidence(authority,cutoff,start)
    count=number(authority["expected"],1,1000)
    if authority["complete"]!="yes" or len(records)!=count:raise ValueError("inventory incomplete")
    for r in records:
        require(r["record_id"])
        evidence(r,cutoff,start)
        if r["version"]!=authority["version"]:raise ValueError("wrong scope version")
    if duplicates(records,lambda r:r["record_id"]) or duplicates([authority]+records,lambda r:r["evidence"]):
        raise ValueError("duplicate record or receipt")
def review(authorities,records,cutoff,compute):
    aa=group(authorities,lambda r:r["scope"]);rr=group(records,lambda r:r["scope"])
    results=[]
    for key in sorted(set(aa)|set(rr)):
        ar=aa.get(key,[]);re=rr.get(key,[])
        out={"scope":key,"known_expected":None,"observed_count":len(re),"result":None,"status":"held"}
        try:
            if len(ar)!=1 or not key:raise ValueError("authority absent or duplicate")
            a=ar[0];out["known_expected"]=number(a["expected"],1,1000)
            inventory(a,re,cutoff)
            out["result"],out["status"]=compute(a,re)
        except ValueError:pass
        results.append(out)
    return {"scopes":results,"summary":summary([r["status"] for r in results],{"aligned"})}

def unit(a,records):
    require(a["unit"])
    if any(r["unit"]!=a["unit"] for r in records):raise ValueError("unit mismatch")
def signed(value,maximum=10000000):
    if not re.fullmatch("-?[0-9]{1,10}",value):raise ValueError("signed integer required")
    n=int(value)
    if abs(n)>maximum:raise ValueError("out of bounds")
    return n

def exact(n,d):
    if d<=0 or n<0 or n%d:raise ValueError("nonnegative whole-unit result required")
    return n//d
TITLE = 'Signage Counter Generation Reset Delta Audit'
INPUTS = ['authorities', 'records']

A='scope version expected complete admin from_at observed_at evidence unit logical_counter claimed_pre claimed_post claimed_total'
R='scope version record_id admin observed_at evidence unit role logical_counter sequence generation count from_generation to_generation old_terminal new_opening'

def compute(a,records):
    unit(a,records);require(a["logical_counter"])
    if a["unit"]!="count" or len(records) not in {2,3}:raise ValueError()
    by_role={};seq=set()
    for r in records:
        role=r["role"];s=number(r["sequence"],1,1000000)
        if role not in {"BEFORE","RESET","AFTER"} or role in by_role or s in seq or r["logical_counter"]!=a["logical_counter"]:raise ValueError()
        by_role[role]=(s,r);seq.add(s)
    if "BEFORE" not in by_role or "AFTER" not in by_role:raise ValueError()
    s1,b=by_role["BEFORE"];s2,c=by_role["AFTER"]
    if s1>=s2 or stamp(b["observed_at"])>stamp(c["observed_at"]):raise ValueError()
    for r in (b,c):
        require(r["generation"])
        if any(r[k] for k in ("from_generation","to_generation","old_terminal","new_opening")):raise ValueError()
    n1=number(b["count"],0,1000000);n2=number(c["count"],0,1000000)
    if b["generation"]==c["generation"]:
        if len(records)!=2 or n2<n1:raise ValueError()
        pre=n2-n1;post=0
    else:
        if len(records)!=3 or "RESET" not in by_role:raise ValueError()
        sr,r=by_role["RESET"]
        if not s1<sr<s2 or not stamp(b["observed_at"])<=stamp(r["observed_at"])<=stamp(c["observed_at"]):raise ValueError()
        if r["generation"] or r["count"] or (r["from_generation"],r["to_generation"])!=(b["generation"],c["generation"]):raise ValueError()
        old=number(r["old_terminal"],n1,1000000);opening=number(r["new_opening"],0,n2)
        pre=old-n1;post=n2-opening
    total=pre+post;claims=[number(a[k],0,2000000) for k in ("claimed_pre","claimed_post","claimed_total")]
    return {"pre":pre,"post":post,"total":total,"claimed_pre":claims[0],"claimed_post":claims[1],"claimed_total":claims[2]},"aligned" if (pre,post,total)==tuple(claims) else "held"

def run(authorities,records,cutoff):
    return review(rows(authorities,A),rows(records,R),cutoff,compute)


if __name__ == "__main__": main()
