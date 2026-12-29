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
    if not re.fullmatch("-?[0-9]{1,10}",value):raise ValueError("signed integer required")
    n=int(value)
    if abs(n)>maximum:raise ValueError("out of bounds")
    return n

def exact(n,d):
    if d<=0 or n<0 or n%d:raise ValueError("nonnegative whole-unit result required")
    return n//d
TITLE = 'Salon Three Phase Staff Vs Station Occupancy Audit'
INPUTS = ['authorities', 'records']

A='scope version expected complete admin from_at observed_at evidence unit start claimed_gap_start claimed_gap_end claimed_end claimed_station claimed_staff claimed_released'
R='scope version record_id admin observed_at evidence unit phase minutes staff_state release_receipt'

def compute(a,records):
    unit(a,records)
    if len(records)!=4 or a["unit"]!="minute" or {r["phase"] for r in records}!={"A","G","F","C"}:raise ValueError()
    by={r["phase"]:r for r in records};dur={k:number(r["minutes"],0 if k in {"G","C"} else 1,10000) for k,r in by.items()}
    gap=by["G"];require(gap["release_receipt"])
    if gap["staff_state"]!="RELEASED" or gap["release_receipt"] in {a["evidence"],*(r["evidence"] for r in records)}:raise ValueError()
    if any(by[k]["staff_state"]!="OCCUPIED" or by[k]["release_receipt"] for k in ("A","F","C")):raise ValueError()
    start=number(a["start"],0,100000);gs=start+dur["A"];ge=gs+dur["G"];station=sum(dur.values());staff=station-dur["G"];end=start+station
    keys=["gap_start","gap_end","end","station","staff","released"];values=[gs,ge,end,station,staff,dur["G"]]
    claims=[number(a["claimed_"+k],0,140000) for k in keys]
    return {**dict(zip(keys,values)),**{"claimed_"+k:v for k,v in zip(keys,claims)}},"aligned" if values==claims else "held"

def run(authorities,records,cutoff):
    return review(rows(authorities,A),rows(records,R),cutoff,compute)


if __name__ == "__main__": main()
