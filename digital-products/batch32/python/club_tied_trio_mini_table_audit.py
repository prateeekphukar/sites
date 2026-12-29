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

def aliases(a,fields):
    out=[a[k] for k in fields.split()]
    require(*out)
    if len(set(out))!=len(out):raise ValueError("duplicate roster alias")
    return out
def score(r):
    if r["state"]!="COMPLETED":raise ValueError("completion required")
    return number(r["home_score"],0,10000),number(r["away_score"],0,10000)
TITLE = 'Club Tied Trio Mini Table Audit'
INPUTS = ['authorities', 'records']

A='scope version expected complete admin from_at observed_at evidence team_a team_b team_c overall_a overall_b overall_c claimed_points_a claimed_points_b claimed_points_c claimed_diff_a claimed_diff_b claimed_diff_c'
R='scope version record_id admin observed_at evidence home away state home_score away_score'

def signed(value):
    if not re.fullmatch("-?[0-9]{1,5}",value):raise ValueError()
    n=int(value)
    if not -20000<=n<=20000:raise ValueError()
    return n
def compute(a,records):
    from itertools import combinations
    roster=aliases(a,"team_a team_b team_c")
    if len(records)!=3 or len({number(a["overall_"+c],0,10000) for c in "abc"})!=1:raise ValueError()
    expected={tuple(sorted(p)) for p in combinations(roster,2)};seen=set()
    table={team:{"points":0,"for":0,"against":0} for team in roster}
    for r in records:
        h=r["home"];v=r["away"];pair=tuple(sorted((h,v)))
        if pair not in expected or pair in seen:raise ValueError()
        seen.add(pair);hs,vs=score(r)
        table[h]["for"]+=hs;table[h]["against"]+=vs;table[v]["for"]+=vs;table[v]["against"]+=hs
        table[h]["points"]+=3 if hs>vs else 1 if hs==vs else 0
        table[v]["points"]+=3 if vs>hs else 1 if vs==hs else 0
    if seen!=expected:raise ValueError()
    matches=True
    for suffix,t in zip("abc",roster):
        row=table[t];row["difference"]=row["for"]-row["against"]
        row["claimed_points"]=number(a["claimed_points_"+suffix],0,6);row["claimed_difference"]=signed(a["claimed_diff_"+suffix])
        matches=matches and (row["points"],row["difference"])==(row["claimed_points"],row["claimed_difference"])
    return {"mini_table":table,"pair_count":len(seen)},"aligned" if matches else "held"

def run(authorities,records,cutoff):
    return review(rows(authorities,A),rows(records,R),cutoff,compute)


if __name__ == "__main__": main()
