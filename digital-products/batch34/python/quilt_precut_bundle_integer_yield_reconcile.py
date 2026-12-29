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
TITLE = 'Quilt Precut Bundle Integer Yield Reconcile'
INPUTS = ['authorities', 'records']

A='scope version expected complete admin from_at observed_at evidence unit target_bundles claimed_capacity'
R='scope version record_id admin observed_at evidence unit component stock per_bundle claimed_leftover'

def compute(a,records):
    unit(a,records)
    if len(records)!=3 or a["unit"]!="pieces" or duplicates(records,lambda r:r["component"]):raise ValueError()
    parsed=[]
    for r in records:
        stock=number(r["stock"],0,1000000);req=number(r["per_bundle"],1,1000000);claim=number(r["claimed_leftover"],0,1000000)
        parsed.append((r["component"],stock,req,claim))
    capacity=min(stock//req for _,stock,req,_ in parsed)
    target=number(a["target_bundles"],0,1000000);claim_cap=number(a["claimed_capacity"],0,1000000)
    out=[]
    for component,stock,req,claim in sorted(parsed):
        out.append({"component":component,"individual_capacity":stock//req,"leftover_at_capacity":stock-capacity*req,"claimed_leftover":claim})
    matches=claim_cap==capacity and all(x["leftover_at_capacity"]==x["claimed_leftover"] for x in out)
    return {"components":out,"bundle_capacity":capacity,"claimed_capacity":claim_cap,"target_bundles":target,"target_shortfall":max(0,target-capacity),"claims_match":matches},"aligned" if matches and target<=capacity else "held"

def run(authorities,records,cutoff):
    return review(rows(authorities,A),rows(records,R),cutoff,compute)


if __name__ == "__main__": main()
