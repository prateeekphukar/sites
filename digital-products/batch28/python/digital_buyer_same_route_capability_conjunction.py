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
TITLE = 'Digital Buyer Same Route Capability Conjunction'
INPUTS = ['scenarios', 'capabilities', 'routes', 'observations']

def run(scenarios,capabilities,routes,observations,now):
    ss=rows(scenarios,"release scenario version expected_capabilities expected_routes complete_inventory scenario_admin evidence_from snapshot_at evidence")
    cc=rows(capabilities,"release scenario version capability capability_admin snapshot_at evidence")
    rr=rows(routes,"release scenario version route route_admin snapshot_at evidence")
    oo=rows(observations,"release scenario version route capability state observation_id observed_at evidence")
    key=lambda r:(r['release'],r['scenario']);sg=group(ss,key);cg=group(cc,key);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(ss+cc+rr+oo,lambda r:r['evidence']);sids=duplicates(ss,lambda r:r['scenario_admin']);cids=duplicates(cc,lambda r:r['capability_admin']);rids=duplicates(rr,lambda r:r['route_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    out=[]
    for k in sorted(set(sg)|set(cg)|set(rg)|set(og)):
        s,c,r,o=sg[k],cg[k],rg[k],og[k];valid=False;expected_c=expected_r=None;valid_caps=set();valid_routes=set();invalid_caps=[];invalid_routes=[];reports=[];union=set()
        try:
            require(*k)
            if len(s)!=1:raise ValueError()
            q=s[0];expected_c=number(q['expected_capabilities'],1,50);expected_r=number(q['expected_routes'],1,50)
            require(q['version'],q['scenario_admin'],q['evidence'])
            if q['scenario_admin'] in sids or q['evidence'] in refs or q['complete_inventory']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
            floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        a=group(c,lambda x:x['capability']);b=group(r,lambda x:x['route'])
        for ck,g in sorted(a.items()):
            try:
                require(ck)
                if not valid or len(g)!=1:raise ValueError()
                x=g[0];require(x['capability_admin'],x['evidence'])
                if x['capability_admin'] in cids or x['evidence'] in refs or x['version']!=q['version'] or stamp(x['snapshot_at'])!=now:raise ValueError()
                valid_caps.add(ck)
            except (ValueError,OverflowError):invalid_caps.append(ck)
        for rk,g in sorted(b.items()):
            try:
                require(rk)
                if not valid or len(g)!=1:raise ValueError()
                x=g[0];require(x['route_admin'],x['evidence'])
                if x['route_admin'] in rids or x['evidence'] in refs or x['version']!=q['version'] or stamp(x['snapshot_at'])!=now:raise ValueError()
                valid_routes.add(rk)
            except (ValueError,OverflowError):invalid_routes.append(rk)
        required_caps={z for z in a if z};required_routes={z for z in b if z}
        inventory_complete=valid and len(c)==expected_c==len(valid_caps) and len(r)==expected_r==len(valid_routes) and not invalid_caps and not invalid_routes
        obs=group(o,lambda x:x['route']);eligible_count=0
        for rk in sorted(set(b)|set(obs)):
            g=group(obs[rk],lambda x:x['capability']);states=[];counts=Counter()
            # Unknown route has no fabricated capability denominator.
            scope_caps=required_caps if rk in required_routes else set()
            for ck in sorted(scope_caps|set(g)):
                records=g[ck];status='hold_invalid'
                try:
                    require(rk,ck)
                    if rk not in valid_routes or ck not in valid_caps:status='hold_unknown_or_invalid_key'
                    elif not records:status='missing'
                    elif len(records)!=1:status='hold_duplicate_pair'
                    else:
                        x=records[0];require(x['observation_id'],x['evidence'])
                        if x['observation_id'] in oids or x['evidence'] in refs or x['version']!=q['version'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                        if x['state'] not in {'SUPPORTED','UNSUPPORTED','UNKNOWN'}:status='hold_unknown_state'
                        else:
                            status=x['state'].lower()
                            if status=='supported':union.add(ck)
                except (ValueError,OverflowError):pass
                counts[status]+=1;states.append({'capability':ck,'status':status})
            eligible=inventory_complete and rk in required_routes and counts['supported']==len(scope_caps)>0 and len(states)==len(scope_caps)
            eligible_count+=int(eligible)
            reports.append({'route':rk,'required_capabilities':len(scope_caps),'supported':counts['supported'],'unsupported':counts['unsupported'],'unknown':counts['unknown'],'missing':counts['missing'],'held':sum(n for st,n in counts.items() if st.startswith('hold_')),'eligible':eligible,'capabilities':states})
        held_obs=any(row['held'] for row in reports);complete=inventory_complete and not held_obs and all(x['route'] in required_routes and x['missing']==0 for x in reports)
        out.append({'release':k[0],'scenario':k[1],'required_capabilities_known':len(required_caps),'expected_routes_known':len(required_routes),'inventory_complete':inventory_complete,'held_capability_keys':invalid_caps,'held_route_keys':invalid_routes,'union_supported_count':len(union),'eligible_routes':eligible_count if inventory_complete else None,'routes':reports,'status':'documented_eligible_route' if complete and eligible_count>0 else 'hold_no_eligible_or_incomplete'})
    return {'scenarios':out,**summary([r['status'] for r in out],{'documented_eligible_route'})}

if __name__ == "__main__": main()
