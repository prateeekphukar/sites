import {hold,expectUnit,nonneg,positive,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'s');const e=nonneg(x.epoch,'epoch'),L=positive(x.cycle,'cycle'),o=nonneg(x.offset,'offset'),d=positive(x.duration,'duration'),a=nonneg(x.start,'start'),b=nonneg(x.end,'end');if(a>=b)throw Error('window must be positive');if(o+d>L)throw Error('slot outside cycle');
 const kMin=Math.max(0,Math.ceil((a-e-o)/L)),kMax=Math.floor((b-d-e-o)/L),count=Math.max(0,kMax-kMin+1),first=count?e+o+kMin*L:null,last=count?e+o+kMax*L:null,claimedCount=int(x.claimedCount,0,1000000,'claimed count'),claimedFirst=x.claimedFirst===null?null:nonneg(x.claimedFirst,'claimed first'),claimedLast=x.claimedLast===null?null:nonneg(x.claimedLast,'claimed last'),matches=claimedCount===count&&claimedFirst===first&&claimedLast===last;
 return {status:matches?'complete':'held',kMin,kMax,count,first,last,claimedCount,claimedFirst,claimedLast,matches}
})}
