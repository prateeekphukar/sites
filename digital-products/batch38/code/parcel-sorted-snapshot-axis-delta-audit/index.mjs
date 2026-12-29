import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,axes,int,bool,exactArray} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const ids=new Set,ev=new Set,input=pair(x.snapshots,'snapshots');distinctAlias(input,'snapshot');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {snapshot:r.snapshot,sorted:axes(r.axes,'snapshot axes').sort((a,b)=>a-b)}});
 const deltas=rows[0].sorted.map((n,i)=>Math.abs(n-rows[1].sorted[i])),max=Math.max(...deltas),tolerance=int(x.tolerance,0,10000,'tolerance'),within=max<=tolerance,claimedDeltas=exactArray(x.claimedDeltas,3,'claimed deltas');const claim=claimedDeltas.map(v=>int(v,0,10000,'claimed delta')),claimedMax=int(x.claimedMax,0,10000,'claimed max'),claimedWithin=bool(x.claimedWithin,'claimed flag'),matches=deltas.every((v,i)=>v===claim[i])&&max===claimedMax&&within===claimedWithin;
 return {status:matches&&within?'complete':'held',rows,deltas,max,tolerance,within,claimedDeltas:claim,claimedMax,claimedWithin,matches}
})}
