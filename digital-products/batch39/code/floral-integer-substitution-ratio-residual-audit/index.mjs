import {hold,expectUnit,matchUnit,receipt,alias,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const ids=new Set,ev=new Set,p=x.primary,su=x.substitute;receipt(p,x,ids,ev);receipt(su,x,ids,ev);matchUnit(p,x);matchUnit(su,x);const primary=alias(p.alias,'primary alias'),substitute=alias(su.alias,'substitute alias');if(primary===substitute)throw Error('duplicate primary/substitute alias');
 const N=nonneg(x.N,'N'),P=int(p.count,0,N,'P'),A=nonneg(su.count,'A'),r=int(x.r,1,1000,'r'),s=int(x.s,1,1000,'s'),k=Math.min(Math.floor((N-P)/r),Math.floor(A/s)),equivalent=k*r,consumed=k*s,unmet=N-P-equivalent,unused=A-consumed,actual={k,equivalent,consumed,unmet,unused},claims={};for(const v of Object.keys(actual))claims[v]=nonneg(x.claims?.[v],'claimed '+v);const matches=Object.keys(actual).every(v=>actual[v]===claims[v]);
 return {status:matches?'complete':'held',primary,substitute,N,P,A,r,s,actual,claims,matches}
})}
