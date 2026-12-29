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
TITLE = 'Digital Package Start Node Reachability Audit'
INPUTS = ['graphs', 'nodes', 'edges']

from collections import deque
def distances(start,adj,blocked=None):
    if start==blocked:return {}
    result={start:0};queue=deque([start])
    while queue:
        u=queue.popleft()
        for v in sorted(adj[u]):
            if v!=blocked and v not in result:result[v]=result[u]+1;queue.append(v)
    return result
def cycle_member(start,adj):
    queue=list(adj[start]);seen=set()
    while queue:
        x=queue.pop()
        if x==start:return True
        if x not in seen:seen.add(x);queue.extend(adj[x]-seen)
    return False
def run(graphs,nodes,edges,now):
    gg=rows(graphs,"release version start_node checkpoint_node expected_nodes complete_node_inventory graph_admin evidence_from snapshot_at evidence")
    nn=rows(nodes,"release version node required node_admin snapshot_at evidence")
    ee=rows(edges,"release version from_node to_node edge_id observed_at evidence")
    key=lambda r:r['release'];ag=group(gg,key);ng=group(nn,key);eg=group(ee,key)
    refs=duplicates(gg+nn+ee,lambda r:r['evidence']);gids=duplicates(gg,lambda r:r['graph_admin']);nids=duplicates(nn,lambda r:r['node_admin']);eids=duplicates(ee,lambda r:r['edge_id'])
    pairs=duplicates(ee,lambda r:(r['release'],r['from_node'],r['to_node']))
    out=[]
    for k in sorted(set(ag)|set(ng)|set(eg)):
        g,n,e=ag[k],ng[k],eg[k];valid=False;expected=None;start=checkpoint=None;den=0;uncertain=False;items=[];valid_nodes=set();required_nodes=set();edge_rows=[];adj=defaultdict(set)
        try:
            require(k)
            if len(g)!=1:raise ValueError()
            q=g[0];expected=number(q['expected_nodes'],3,50);require(q['version'],q['start_node'],q['checkpoint_node'],q['graph_admin'],q['evidence'])
            if q['graph_admin'] in gids or q['evidence'] in refs or q['complete_node_inventory']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
            floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            start=q['start_node'];checkpoint=q['checkpoint_node'];valid=True
        except (ValueError,OverflowError):pass
        for nk,rows_at in sorted(group(n,lambda r:r['node']).items()):
            req=None;status='hold_invalid_node'
            flags={x['required'] for x in rows_at}
            if flags=={'yes'} and k and nk:req=True;den+=1;required_nodes.add(nk)
            elif flags=={'no'} and k and nk:req=False
            else:uncertain=True
            try:
                require(nk)
                if not valid or len(rows_at)!=1:raise ValueError()
                x=rows_at[0];require(x['node_admin'],x['evidence'])
                if x['node_admin'] in nids or x['evidence'] in refs or x['version']!=q['version'] or req is None or stamp(x['snapshot_at'])!=now:raise ValueError()
                valid_nodes.add(nk);status='valid_node'
            except (ValueError,OverflowError):pass
            items.append({'node':nk,'required':req,'status':status,'minimum_hops':None,'minimum_hops_via_checkpoint':None,'minimum_hops_bypass':None,'in_cycle':None})
        size_valid=valid and len(n)<=50 and len(e)<=2500
        for x in e:
            status='hold_invalid_edge'
            try:
                require(x['from_node'],x['to_node'],x['edge_id'],x['evidence'])
                if not size_valid:status='hold_graph_or_size'
                elif x['edge_id'] in eids or x['evidence'] in refs or (k,x['from_node'],x['to_node']) in pairs or x['version']!=q['version'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                elif x['from_node'] not in valid_nodes or x['to_node'] not in valid_nodes:status='hold_unknown_endpoint'
                else:adj[x['from_node']].add(x['to_node']);status='valid_edge'
            except (ValueError,OverflowError):pass
            edge_rows.append({'edge_id':x['edge_id'],'status':status})
        reached=disconnected=via=bypass=bypass_only=checkpoint_reachable=None;cycles=[];detached=[]
        scope_ok=size_valid and start in valid_nodes and checkpoint in valid_nodes and start!=checkpoint and start not in required_nodes and checkpoint not in required_nodes
        if size_valid and start in valid_nodes:
            dist=distances(start,adj);reached=len(required_nodes&set(dist));disconnected=den-reached
            cycles=sorted(v for v in valid_nodes if cycle_member(v,adj));detached=[v for v in cycles if v not in dist]
            through={};byp={}
            if scope_ok:
                checkpoint_reachable=checkpoint in dist
                if checkpoint_reachable:through={v:dist[checkpoint]+n for v,n in distances(checkpoint,adj).items()}
                byp=distances(start,adj,blocked=checkpoint)
                via=len(required_nodes&set(through));bypass=len(required_nodes&set(byp));bypass_only=len((required_nodes&set(byp))-set(through))
            for x in items:
                nk=x['node']
                if nk in valid_nodes:
                    x['minimum_hops']=dist.get(nk);x['in_cycle']=nk in cycles
                    if scope_ok:
                        x['minimum_hops_via_checkpoint']=through.get(nk);x['minimum_hops_bypass']=byp.get(nk)
                    x['status']='reachable' if nk in dist else 'unreachable_in_recorded_graph'
                    if nk in required_nodes and scope_ok and nk in dist and nk not in through:x['status']='hold_no_checkpoint_route'
        complete=scope_ok and not uncertain and len(n)==expected==len(valid_nodes) and den>0 and via==den and all(x['status']=='valid_edge' for x in edge_rows)
        out.append({'release':k,'start_node':start,'checkpoint_node':checkpoint,'expected_nodes':expected,'known_node_rows':len(n),'required_nodes':den,'reachable_required':reached,'disconnected_required':disconnected,'checkpoint_reachable':checkpoint_reachable,'via_checkpoint_required':via,'bypass_reachable_required':bypass,'bypass_only_required':bypass_only,'cycle_members':cycles,'disconnected_cycle_members':detached,'nodes':items,'edges':edge_rows,'status':'documented_checkpoint_reachability' if complete else 'hold_graph_or_checkpoint'})
    return {'graphs':out,**summary([r['status'] for r in out],{'documented_checkpoint_reachability'})}

if __name__ == "__main__": main()
