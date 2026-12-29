import {hold,pair,receipt,distinctAlias,unit,matchUnit,nonneg} from '../common.mjs';
export function run(x){return hold(x,()=>{
 unit(x);const ids=new Set,ev=new Set,input=pair(x.tenders,'tenders');distinctAlias(input,'tender');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const captured=nonneg(r.captured,'captured'),prior=nonneg(r.prior,'prior'),later=nonneg(r.later,'later');if(prior>captured)throw Error('prior exceeds captured');const remaining=captured-prior,excess=Math.max(0,later-remaining);return {tender:r.tender,captured,prior,later,remaining,excess,withinCap:excess===0}});
 const pooledRemaining=rows.reduce((n,r)=>n+r.remaining,0),pooledLater=rows.reduce((n,r)=>n+r.later,0);
 return {status:rows.every(r=>r.withinCap)?'complete':'held',rows,pooledRemaining,pooledLater,pooledWithinCap:pooledLater<=pooledRemaining}
})}
