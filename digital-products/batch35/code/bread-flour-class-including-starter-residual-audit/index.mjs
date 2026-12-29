import {hold,expectUnit,positive,nonneg,int,exactDiv} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'g');const total=positive(x.total,'target total'),aBps=int(x.aBps,0,10000,'A bps'),starterA=nonneg(x.starterA,'starter A'),starterB=nonneg(x.starterB,'starter B'),targetA=exactDiv(total*aBps,10000,'target A'),targetB=total-targetA,freshA=targetA-starterA,freshB=targetB-starterB,freshTotal=freshA+freshB,nonnegative=freshA>=0&&freshB>=0;
 const claimedA=nonneg(x.claimedA,'claimed A'),claimedB=nonneg(x.claimedB,'claimed B'),claimedTotal=nonneg(x.claimedTotal,'claimed total'),matches=freshA===claimedA&&freshB===claimedB&&freshTotal===claimedTotal;
 return {status:nonnegative&&matches?'complete':'held',total,aBps,targetA,targetB,starterA,starterB,freshA,freshB,freshTotal,nonnegative,claimedA,claimedB,claimedTotal,matches}
})}
