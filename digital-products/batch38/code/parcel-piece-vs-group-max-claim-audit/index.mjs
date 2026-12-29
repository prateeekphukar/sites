import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'proxy');const ids=new Set,ev=new Set,input=pair(x.pieces,'pieces');distinctAlias(input,'parcel');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const actual=nonneg(r.actual,'actual proxy'),dim=nonneg(r.dim,'dimension proxy');return {parcel:r.parcel,actual,dim,max:Math.max(actual,dim)}});
 const actualSum=rows.reduce((n,r)=>n+r.actual,0),dimSum=rows.reduce((n,r)=>n+r.dim,0),P=rows.reduce((n,r)=>n+r.max,0),G=Math.max(actualSum,dimSum),gap=P-G,claimedP=int(x.claimedP,0,2000000,'claimed P'),claimedG=int(x.claimedG,0,2000000,'claimed G'),claimedGap=int(x.claimedGap,0,2000000,'claimed gap'),matches=P===claimedP&&G===claimedG&&gap===claimedGap;
 return {status:matches?'complete':'held',rows,actualSum,dimSum,P,G,gap,claimedP,claimedG,claimedGap,matches}
})}
