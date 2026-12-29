import {hold,expectUnit,matchUnit,pair,receipt,alias,distinctAlias,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const ids=new Set,ev=new Set,roles=pair(x.roles,'roles');distinctAlias(roles,'role');
 const rows=roles.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const demand=nonneg(r.demand,'demand'),assigned=nonneg(r.assigned,'assigned');return {role:r.role,demand,assigned,deficit:Math.max(0,demand-assigned)}});
 receipt(x.flex,x,ids,ev);matchUnit(x.flex,x);const flex=alias(x.flex.alias,'flex alias');if(rows.some(r=>r.role===flex))throw Error('flex alias conflicts with role');const S=nonneg(x.flex.count,'flex count'),a=rows[0].deficit,b=rows[1].deficit,U=Math.max(0,a+b-S),V=Math.max(0,S-a-b),C=rows[0].demand+rows[1].demand-U,actual={a,b,U,V,C},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,2000000,'claimed '+k);const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches&&U===0?'complete':'held',rows,flex,S,actual,claims,matches}
})}
