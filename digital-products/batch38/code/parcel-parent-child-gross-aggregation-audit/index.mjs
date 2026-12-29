import {hold,expectUnit,matchUnit,pair,receipt,alias,positive,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'g');const ids=new Set,ev=new Set,logical=new Set;
 const record=r=>{receipt(r,x,ids,ev);matchUnit(r,x);const name=alias(r.item,'item');if(logical.has(name))throw Error('duplicate item alias');logical.add(name);return {item:name,mass:positive(r.mass,'mass')}};
 const rows=pair(x.parents,'parents').map(r=>{const p=record(r),children=pair(r.children,'children').map(q=>{if(q.parent!==p.item)throw Error('wrong parent link');return record(q)}),childSum=children.reduce((n,q)=>n+q.mass,0),residual=p.mass-childSum;if(residual<0)throw Error('child sum exceeds parent gross');return {...p,children,childSum,residual}});
 const parentOnly=rows.reduce((n,r)=>n+r.mass,0),doubleCount=rows.reduce((n,r)=>n+r.childSum,0),mixed=parentOnly+doubleCount,actual={residual1:rows[0].residual,residual2:rows[1].residual,parentOnly,mixed,doubleCount},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,6000000,'claimed '+k);const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches?'complete':'held',rows,actual,claims,matches}
})}
