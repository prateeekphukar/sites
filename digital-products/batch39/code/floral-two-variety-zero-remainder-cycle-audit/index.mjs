import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,int,gcd,lcm} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const ids=new Set,ev=new Set,input=pair(x.varieties,'varieties');distinctAlias(input,'variety');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const a=int(r.a,1,1000,'stems per design'),b=int(r.b,1,1000,'bunch size');return {variety:r.variety,a,b,cycle:b/gcd(a,b)}});
 const [a,b]=rows,L=lcm(a.cycle,b.cycle),actual={c1:a.cycle,c2:b.cycle,L,bunch1:L*a.a/a.b,bunch2:L*b.a/b.b},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],1,1000000000,'claimed '+k);const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches?'complete':'held',rows,actual,claims,matches}
})}
