import {object,row,arr,id,amount,instant,optInstant,optText,groups,duplicateSet,rounded,significant,iso} from '../common.mjs';
export function run(input){
 object(input);const cutoff=instant(input.cutoff,'cutoff');
 const plans=arr(input.plans,'plans').map(x=>{row(x);return {batchId:id(x.batchId),revision:id(x.revision),unit:id(x.unit),planned:amount(x.planned,'planned yield'),evidence:optText(x.evidence,'planned evidence')}});
 const results=arr(input.observations,'observations').map(x=>{row(x);return {recordId:id(x.recordId),batchId:id(x.batchId),revision:id(x.revision),unit:id(x.unit),actual:amount(x.actual,'actual yield'),at:optInstant(x.at,'observation at'),evidence:optText(x.evidence,'observation evidence')}});
 const pm=groups(plans,x=>x.batchId),om=groups(results,x=>x.batchId),dups=duplicateSet(results,x=>x.recordId),refs=duplicateSet(results.filter(x=>x.evidence),x=>x.evidence);
 const rows=[...pm].map(([batchId,ps])=>{let p=ps[0],all=om.get(batchId)||[],os=all.filter(x=>x.at!==null&&x.at<=cutoff),o=os[0],r=[];
  if(ps.length!==1)r.push('duplicate-plan');
  if(p.planned===null||p.planned<=0||!p.evidence)r.push('planned-yield-not-evidenced');
  if(all.some(x=>dups.has(x.recordId)))r.push('duplicate-observation-id');
  if(all.some(x=>x.evidence&&refs.has(x.evidence)))r.push('duplicate-observation-evidence');
  if(all.some(x=>x.at===null))r.push('unknown-observation-date');
  if(os.length!==1)r.push(os.length?'ambiguous-observed-yield':'missing-cutoff-observation');
  if(o){if(o.revision!==p.revision||o.unit!==p.unit)r.push('revision-or-unit-mismatch');if(o.actual===null||!o.evidence)r.push('actual-yield-not-evidenced');}
  let valid=!r.length,ratio=valid?o.actual/p.planned:null;
  if(valid&&(!Number.isFinite(ratio)||ratio>1e12)){r.push('ratio-outside-supported-range');valid=false;}
  return {batchId,revision:p.revision,unit:p.unit,status:valid?'variance-calculated':'hold',planned:ps.length===1?p.planned:null,actual:valid?o.actual:null,variance:valid?rounded(o.actual-p.planned):null,actualToPlannedRatio:valid?significant(ratio):null,reasons:r};
 });
 return {cutoff:iso(cutoff),rows,futureObservationIds:results.filter(x=>x.at!==null&&x.at>cutoff).map(x=>x.recordId),unmatchedObservationIds:results.filter(x=>!pm.has(x.batchId)).map(x=>x.recordId),notice:'Comparison of supplied batch yield records only; no cause, cooking, quality or food-safety conclusion.'};
}
