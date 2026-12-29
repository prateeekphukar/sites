import {hold,expectUnit,day,int,bool} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'day');const E=day(x.E,'E'),S=day(x.S,'S'),b=int(x.b,0,365,'buffer'),g1=int(x.g1,1,365,'g1'),g2=int(x.g2,1,365,'g2'),r3=E-b,r2=r3-g2,r1=r2-g1,slack=r1-S,feasible=slack>=0,actual={r3,r2,r1,slack,feasible},claims={};for(const k of ['r3','r2','r1','slack'])claims[k]=int(x.claims?.[k],-101095,100000,'claimed '+k);claims.feasible=bool(x.claims?.feasible,'claimed feasible');const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches&&feasible?'complete':'held',E,S,b,g1,g2,actual,claims,matches}
})}
