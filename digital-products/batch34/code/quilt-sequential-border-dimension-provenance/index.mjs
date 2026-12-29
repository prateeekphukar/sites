import {hold,pair,receipt,distinctAlias,expectUnit,matchUnit,positive,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const baseW=positive(x.baseW,'base W'),baseH=positive(x.baseH,'base H'),ids=new Set,ev=new Set,input=pair(x.tiers,'tiers');distinctAlias(input,'tier');let w=baseW,h=baseH;
 const tiers=input.map((r,i)=>{receipt(r,x,ids,ev);matchUnit(r,x);if(r.sequence!==i+1)throw Error('tier sequence must be 1 then 2');const l=nonneg(r.left,'left'),right=nonneg(r.right,'right'),t=nonneg(r.top,'top'),b=nonneg(r.bottom,'bottom'),claimedW=int(r.claimedW,1,5000000,'claimed W'),claimedH=int(r.claimedH,1,5000000,'claimed H'),priorW=w,priorH=h;w+=l+right;h+=t+b;return {tier:r.tier,sequence:r.sequence,priorW,priorH,addedW:l+right,addedH:t+b,width:w,height:h,claimedW,claimedH,wMatches:w===claimedW,hMatches:h===claimedH}});
 return {status:tiers.every(r=>r.wMatches&&r.hMatches)?'complete':'held',baseW,baseH,tiers,finalW:w,finalH:h}
})}
