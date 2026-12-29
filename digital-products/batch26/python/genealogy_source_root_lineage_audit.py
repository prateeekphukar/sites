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
TITLE = 'Genealogy Source Root Lineage Audit'
INPUTS = ['questions', 'roots', 'citations']

def run(questions,roots,citations,now):
    qq=rows(questions,"question minimum_distinct_roots question_admin evidence_from snapshot_at evidence")
    rr=rows(roots,"question root_alias root_locator root_admin snapshot_at evidence")
    cc=rows(citations,"question citation_id root_alias kind locator lineage_evidence citation_admin observed_at evidence")
    key=lambda r:r['question'];qg=group(qq,key);rg=group(rr,key);cg=group(cc,key)
    refs=duplicates(qq+rr+cc,lambda r:r['evidence']);qids=duplicates(qq,lambda r:r['question_admin']);rids=duplicates(rr,lambda r:r['root_admin']);cids=duplicates(cc,lambda r:r['citation_admin']);lids=duplicates(cc,lambda r:r['citation_id'])
    lineage_ids=duplicates([r for r in cc if r['lineage_evidence']],lambda r:r['lineage_evidence'])
    role_collisions={r['lineage_evidence'] for r in cc if r['lineage_evidence']}&({r['evidence'] for r in qq+rr+cc}|{r['root_admin'] for r in rr}|{r['citation_admin'] for r in cc})
    out=[]
    for k in sorted(set(qg)|set(rg)|set(cg)):
        q,r,c=qg[k],rg[k],cg[k];valid=False;minimum=None;valid_roots={};held_roots=[];covered=set();citations_out=[]
        try:
            require(k)
            if len(q)!=1:raise ValueError()
            z=q[0];minimum=number(z['minimum_distinct_roots'],1,50)
            require(z['question_admin'],z['evidence'])
            if z['question_admin'] in qids or z['evidence'] in refs or stamp(z['snapshot_at'])!=now:raise ValueError()
            floor=stamp(z['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        root_locators=duplicates(r,lambda x:x['root_locator'])
        for rk,g in sorted(group(r,lambda x:x['root_alias']).items()):
            try:
                require(rk)
                if not valid or len(g)!=1:raise ValueError()
                x=g[0];require(x['root_locator'],x['root_admin'],x['evidence'])
                if x['root_admin'] in rids or x['root_locator'] in root_locators or x['evidence'] in refs or stamp(x['snapshot_at'])!=now:raise ValueError()
                valid_roots[rk]=x['root_locator']
            except (ValueError,OverflowError):held_roots.append(rk)
        for ck,g in sorted(group(c,lambda x:x['citation_id']).items()):
            status='hold_invalid';root=None
            try:
                require(ck)
                if not valid:status='hold_question'
                elif len(g)!=1 or ck in lids:status='hold_duplicate_citation'
                else:
                    x=g[0];require(x['root_alias'],x['locator'],x['citation_admin'],x['evidence'])
                    if x['citation_admin'] in cids or x['evidence'] in refs or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    root=x['root_alias']
                    if root not in valid_roots:status='hold_unknown_or_invalid_root'
                    elif x['kind']=='ROOT':
                        if x['locator']!=valid_roots[root] or x['lineage_evidence']:status='hold_root_locator_mismatch'
                        else:covered.add(root);status='documented_root_citation'
                    elif x['kind']=='DERIVATIVE':
                        if not x['lineage_evidence'] or x['lineage_evidence'] in lineage_ids or x['lineage_evidence'] in role_collisions:status='hold_lineage_evidence'
                        else:covered.add(root);status='documented_derivative_citation'
                    else:status='hold_unknown_kind'
            except (ValueError,OverflowError):pass
            citations_out.append({'citation_id':ck,'root_alias':root,'status':status})
        ok={'documented_root_citation','documented_derivative_citation'}
        count=sum(x['status'] in ok for x in citations_out)
        state='hold_invalid_records' if not valid or held_roots or any(x['status'] not in ok for x in citations_out) else 'documented_root_minimum' if len(covered)>=minimum else 'below_distinct_root_minimum'
        out.append({'question':k,'required_distinct_roots':minimum,'citation_rows':len(c),'documented_citations':count,'distinct_covered_roots':len(covered),'covered_root_aliases':sorted(covered),'held_roots':held_roots,'citations':citations_out,'status':state})
    return {'questions':out,**summary([r['status'] for r in out],{'documented_root_minimum'})}

if __name__ == "__main__": main()
