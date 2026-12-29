import {hold,int,one,expectUnit} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const rows=int(x.rows,1,100,'rows'),columns=int(x.columns,1,100,'columns'),first=one(x.first,['A','B'],'first alias'),total=rows*columns,major=Math.ceil(total/2),minor=Math.floor(total/2),a=first==='A'?major:minor,b=total-a,claimedA=int(x.claimedA,0,10000,'claimed A'),claimedB=int(x.claimedB,0,10000,'claimed B'),aMatches=claimedA===a,bMatches=claimedB===b;
 return {status:aMatches&&bMatches?'complete':'held',rows,columns,total,first,a,b,claimedA,claimedB,claimTotal:claimedA+claimedB,aMatches,bMatches}
})}
