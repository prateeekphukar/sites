import {hold,expectUnit,matchUnit,receipt,alias,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const ids=new Set,ev=new Set,o=x.opening,d1=x.day1,d2=x.day2;for(const r of [o,d1,d2]){receipt(r,x,ids,ev);matchUnit(r,x)}const aliases=[o,d1,d2].map(r=>alias(r.cohort,'cohort'));if(new Set(aliases).size!==3)throw Error('duplicate cohort alias');
 const B=nonneg(o.count,'opening B'),A1=nonneg(d1.arrivals,'A1'),A2=nonneg(d2.arrivals,'A2'),C1=nonneg(d1.capacity,'C1'),C2=nonneg(d2.capacity,'C2');let oldRem=B,A1Rem=A1,A2Rem=A2,cap=C1;
 const consume=(n)=>{const used=Math.min(n,cap);cap-=used;return n-used};
 oldRem=consume(oldRem);A1Rem=consume(A1Rem);const endDay1=oldRem+A1Rem,unused1=cap;cap=C2;oldRem=consume(oldRem);A1Rem=consume(A1Rem);A2Rem=consume(A2Rem);const endDay2=oldRem+A1Rem+A2Rem,unused2=cap,actual={oldRem,A1Rem,A2Rem,endDay1,endDay2,unused1,unused2},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,3000000,'claimed '+k);const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches?'complete':'held',aliases,B,A1,A2,C1,C2,actual,claims,matches}
})}
