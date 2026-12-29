import {hold,expectUnit,nonneg,int,ceilDiv} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const N=nonneg(x.N,'N'),p=int(x.p,0,9999,'p bps'),A=ceilDiv(N*(10000+p),10000),G=ceilDiv(N*10000,10000-p),gap=G-A,claimedA=int(x.claimedA,0,10000000000,'claimed A'),claimedG=int(x.claimedG,0,10000000000,'claimed G'),claimedGap=int(x.claimedGap,0,10000000000,'claimed gap'),matches=A===claimedA&&G===claimedG&&gap===claimedGap;
 return {status:matches?'complete':'held',N,p,A,G,gap,claimedA,claimedG,claimedGap,matches}
})}
