import {hold,expectUnit,nonneg,int,bool} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const T=nonneg(x.T,'T'),N=int(x.N,1,1000,'N'),lo=nonneg(x.lo,'lo'),hi=int(x.hi,lo,1000000,'hi'),q=Math.floor(T/N),r=T%N,low=N-r,high=r,max=q+(r>0?1:0),within=q>=lo&&max<=hi,actual={q,r,low,high,max,within},claims={};for(const k of ['q','r','low','high','max'])claims[k]=nonneg(x.claims?.[k],'claimed '+k);claims.within=bool(x.claims?.within,'claimed within');const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches&&within?'complete':'held',T,N,lo,hi,actual,claims,matches}
})}
