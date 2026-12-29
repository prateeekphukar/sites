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
    if not value or not value.isascii() or not value.isdigit() or len(value)>15:raise ValueError("integer required")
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
    if any("*" in v or "?" in v for r in [authority]+records for v in r.values()):raise ValueError("wildcard not permitted")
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
    if not re.fullmatch("-?[0-9]{1,15}",value):raise ValueError("signed integer required")
    n=int(value)
    if abs(n)>maximum:raise ValueError("out of bounds")
    return n

def exact(n,d):
    if d<=0 or n<0 or n%d:raise ValueError("nonnegative whole-unit result required")
    return n//d

def half_up(n,d):
    if n<0 or d<=0:raise ValueError()
    q,r=divmod(n,d)
    return q+int(2*r>=d)
def rate(r):
    return number(r["numerator"],1,60000),number(r["denominator"],1,1001)
TITLE = 'Timecode Three Segment Rational Rounding Drift Audit'
INPUTS = ['authorities', 'records']

A='scope version expected complete admin from_at observed_at evidence unit claimed_individual claimed_aggregate claimed_delta'
R='scope version record_id admin observed_at evidence unit role position numerator denominator frames claimed_rounded'

def compute(a,records):
    unit(a,records)
    if len(records)!=5 or a["unit"]!="frames":raise ValueError()
    rates={};segments={}
    for r in records:
        if r["role"] in {"SOURCE","TARGET"}:
            if r["role"] in rates or any(r[k] for k in ("position","frames","claimed_rounded")):raise ValueError()
            rates[r["role"]]=rate(r)
        elif r["role"]=="SEGMENT":
            if r["numerator"] or r["denominator"]:raise ValueError()
            i=number(r["position"],1,3)
            if i in segments:raise ValueError()
            segments[i]=(number(r["frames"],0,1000000),number(r["claimed_rounded"],0,60060000000000))
        else:raise ValueError()
    if set(rates)!={"SOURCE","TARGET"} or set(segments)!={1,2,3}:raise ValueError()
    sn,sd=rates["SOURCE"];tn,td=rates["TARGET"];factor=sd*tn;denom=sn*td;out=[];total_frames=0
    for i in (1,2,3):
        f,c=segments[i];v=half_up(f*factor,denom);total_frames+=f
        out.append({"position":i,"rounded":v,"claimed":c,"matches":v==c})
    individual=sum(r["rounded"] for r in out);aggregate=half_up(total_frames*factor,denom);delta=individual-aggregate
    ci=number(a["claimed_individual"],0,180180000000000);ca=number(a["claimed_aggregate"],0,180180000000000);cd=signed(a["claimed_delta"],100)
    return {"segments":out,"individual":individual,"aggregate":aggregate,"delta":delta,"claimed_individual":ci,"claimed_aggregate":ca,"claimed_delta":cd},"aligned" if (individual,aggregate,delta)==(ci,ca,cd) and all(r["matches"] for r in out) else "held"

def run(authorities,records,cutoff):
    return review(rows(authorities,A),rows(records,R),cutoff,compute)


if __name__ == "__main__": main()
