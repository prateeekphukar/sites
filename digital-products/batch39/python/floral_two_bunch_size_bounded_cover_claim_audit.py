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
TITLE = 'Floral Two Bunch Size Bounded Cover Claim Audit'
INPUTS = ['authorities', 'records']

A='scope version expected complete admin from_at observed_at evidence unit pack_a pack_b demand claimed_i claimed_j claimed_total claimed_excess claimed_feasible'
R='scope version record_id admin observed_at evidence unit pack size cap'

def compute(a,records):
    unit(a,records);require(a["pack_a"],a["pack_b"])
    if len(records)!=2 or a["unit"]!="count" or a["pack_a"]==a["pack_b"] or duplicates(records,lambda r:r["pack"]):raise ValueError()
    if {r["pack"] for r in records}!={a["pack_a"],a["pack_b"]}:raise ValueError()
    sizes={r["pack"]:(number(r["size"],1,1000),number(r["cap"],0,6)) for r in records}
    aa,ca=sizes[a["pack_a"]];bb,cb=sizes[a["pack_b"]];d=number(a["demand"],0,12000)
    candidates=[]
    for i in range(ca+1):
        for j in range(cb+1):
            total=i*aa+j*bb
            if total>=d:candidates.append((total-d,i+j,i,j,total))
    feasible=bool(candidates)
    if feasible:
        ex,_,i,j,total=min(candidates);derived=[i,j,total,ex]
    else:derived=[None]*4
    claim=[None if not a[k] else number(a[k],0,6 if k in {"claimed_i","claimed_j"} else 12000) for k in ("claimed_i","claimed_j","claimed_total","claimed_excess")]
    if a["claimed_feasible"] not in {"yes","no"} or (feasible and any(v is None for v in claim)):raise ValueError()
    flag=a["claimed_feasible"]=="yes";match=derived==claim and feasible==flag
    return {"i":derived[0],"j":derived[1],"total":derived[2],"excess":derived[3],"feasible":feasible,"claimed_i":claim[0],"claimed_j":claim[1],"claimed_total":claim[2],"claimed_excess":claim[3],"claimed_feasible":flag},"aligned" if feasible and match else "held"

def run(authorities,records,cutoff):
    return review(rows(authorities,A),rows(records,R),cutoff,compute)


if __name__ == "__main__": main()
