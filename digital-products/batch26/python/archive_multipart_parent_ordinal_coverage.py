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
TITLE = 'Archive Multipart Parent Ordinal Coverage'
INPUTS = ['parents', 'observations']

def ordkey(r):
    try:return (0,number(r['ordinal'],1,50))
    except ValueError:return (1,r['ordinal'])
def run(parents,observations,now):
    pp=rows(parents,"accession revision parent required_part_count parent_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"accession revision parent ordinal part_alias observation_id observed_at evidence")
    key=lambda r:(r['accession'],r['parent']);pg=group(pp,key);og=group(oo,key)
    refs=duplicates(pp+oo,lambda r:r['evidence']);pids=duplicates(pp,lambda r:r['parent_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    versions={k:{r['revision'] for r in g} for k,g in group(pp,lambda r:r['accession']).items()}
    part_ids=duplicates([r for r in oo if r['part_alias']],lambda r:(r['accession'],r['revision'],r['part_alias']))
    out=[]
    for k in sorted(set(pg)|set(og)):
        p,o=pg[k],og[k];valid=False;den=None;matched=0;items=[];missing=[];dup_ord=[];extra=[]
        try:
            require(*k)
            if len(p)!=1:raise ValueError()
            q=p[0];den=number(q['required_part_count'],1,50)
            require(q['revision'],q['parent_admin'],q['evidence'])
            if q['parent_admin'] in pids or q['evidence'] in refs or len(versions[k[0]])!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
            floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        g=group(o,ordkey);required={(0,n) for n in range(1,den+1)} if den is not None else set()
        for pos in sorted(required|set(g)):
            rows_at=g[pos];status='hold_invalid';part=None
            try:
                if pos[0]!=0:status='hold_invalid_ordinal';extra.append(pos[1])
                elif pos not in required:status='hold_excess_or_unknown_parent_ordinal';extra.append(pos[1])
                elif not valid:status='hold_parent'
                elif not rows_at:status='missing_ordinal';missing.append(pos[1])
                elif len(rows_at)!=1:status='hold_duplicate_ordinal';dup_ord.append(pos[1])
                else:
                    x=rows_at[0];require(x['part_alias'],x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or x['revision']!=q['revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    if (k[0],q['revision'],x['part_alias']) in part_ids:status='hold_duplicate_part_alias'
                    else:part=x['part_alias'];matched+=1;status='recorded'
            except (ValueError,OverflowError):pass
            items.append({'ordinal':pos[1],'part_alias':part,'status':status})
        complete=valid and matched==den and all(x['status']=='recorded' for x in items)
        out.append({'accession':k[0],'parent':k[1],'required_count':den,'matched_ordinals':matched,'missing_ordinals':missing,'duplicate_ordinals':dup_ord,'extra_ordinals':extra,'ordinals':items,'status':'complete_parent' if complete else 'hold_incomplete'})
    return {'parents':out,'required_slots_known':sum(x['required_count'] or 0 for x in out),'matched_slots':sum(x['matched_ordinals'] for x in out),'complete_rollup':bool(out) and all(x['status']=='complete_parent' for x in out),**summary([x['status'] for x in out],{'complete_parent'})}

if __name__ == "__main__": main()
