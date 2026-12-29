import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,alias,nonneg} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const ids=new Set,ev=new Set,input=exactArray(x.accessories,3,'accessories');distinctAlias(input,'accessory');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const intake=nonneg(r.intake,'intake'),returned=nonneg(r.returned,'returned'),retained=nonneg(r.retained,'retained'),outstanding=nonneg(r.outstanding,'outstanding');if(retained>0){const e=alias(r.retainedEvidence,'retained evidence');if(ev.has(e)||e===x.evidence)throw Error('duplicate retained evidence');ev.add(e)}else if(r.retainedEvidence!==null&&r.retainedEvidence!==undefined)throw Error('unexpected retained evidence for zero count');
 const accounted=returned+retained+outstanding,delta=accounted-intake,excess=Math.max(0,delta),shortage=Math.max(0,-delta);return {accessory:r.accessory,intake,returned,retained,outstanding,accounted,delta,excess,shortage,closed:delta===0}});
 const totalIntake=rows.reduce((n,r)=>n+r.intake,0),totalAccounted=rows.reduce((n,r)=>n+r.accounted,0),excess=rows.reduce((n,r)=>n+r.excess,0),shortage=rows.reduce((n,r)=>n+r.shortage,0);
 return {status:rows.every(r=>r.closed)?'complete':'held',rows,totalIntake,totalAccounted,excess,shortage}
})}
