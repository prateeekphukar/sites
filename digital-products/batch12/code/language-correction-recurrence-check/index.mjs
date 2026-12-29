import {object,row,arr,id,instant,optInstant,optText,one,groups,duplicateSet,tuple,pct,iso} from '../common.mjs';
export function run(input){
 object(input);const cutoff=instant(input.cutoff,'cutoff');
 const corrections=arr(input.corrections,'corrections').map(x=>{row(x);return {correctionId:id(x.correctionId),learnerId:id(x.learnerId),errorKey:id(x.errorKey),baselineContextId:id(x.baselineContextId),at:optInstant(x.at,'baseline at'),state:one(x.state,['verified','unverified'],'baseline state'),reference:optText(x.reference,'correction reference')}});
 const later=arr(input.evaluations,'evaluations').map(x=>{row(x);return {recordId:id(x.recordId),correctionId:id(x.correctionId),learnerId:id(x.learnerId),errorKey:id(x.errorKey),contextId:id(x.contextId),at:optInstant(x.at,'evaluation at'),outcome:one(x.outcome,['recurrence','corrected','unassessed'],'evaluator outcome'),reference:optText(x.reference,'evaluation reference')}});
 const cg=groups(corrections,x=>x.correctionId),eg=groups(later,x=>x.correctionId),dup=duplicateSet(later,x=>x.recordId),refs=duplicateSet([...corrections,...later].filter(x=>x.reference),x=>x.reference);
 const rows=[...cg].map(([correctionId,cs])=>{
  const c=cs[0],all=eg.get(correctionId)||[],due=all.filter(x=>x.at!==null&&x.at<=cutoff),reasons=[],contexts=[];
  if(cs.length!==1||c.state!=='verified'||c.at===null||c.at>cutoff||!c.reference)reasons.push('baseline-not-uniquely-verified');
  if(c.reference&&refs.has(c.reference))reasons.push('duplicate-baseline-reference');
  if(all.some(x=>x.at===null))reasons.push('unknown-evaluation-date');
  if(!due.length)reasons.push('no-cutoff-evaluation');
  for(const [contextId,es] of groups(due,x=>x.contextId)){
   const e=es[0],rr=[];
   if(es.length!==1)rr.push('ambiguous-context-evaluation');
   if(es.some(x=>dup.has(x.recordId)))rr.push('duplicate-evaluation-id');
   if(es.some(x=>x.reference&&refs.has(x.reference)))rr.push('duplicate-reference');
   if(contextId===c.baselineContextId)rr.push('replayed-baseline-context');
   if(c.at===null||e.at<=c.at)rr.push('not-later-than-baseline');
   if(e.learnerId!==c.learnerId||e.errorKey!==c.errorKey)rr.push('learner-or-error-key-mismatch');
   if(e.outcome==='unassessed'||!e.reference)rr.push('outcome-not-assessed');
   if(reasons.includes('baseline-not-uniquely-verified')||reasons.includes('duplicate-baseline-reference'))rr.push('baseline-held');
   contexts.push({contextId,status:rr.length?'hold':e.outcome,reasons:rr});
  }
  if(contexts.some(x=>x.status==='hold'))reasons.push('context-evaluation-held');
  let assessed=contexts.filter(x=>x.status!=='hold').length,recurrences=contexts.filter(x=>x.status==='recurrence').length;
  return {correctionId,learnerId:c.learnerId,errorKey:c.errorKey,status:reasons.length?'hold':'evaluations-recorded',contexts,contextCount:contexts.length,assessedCount:assessed,recurrenceCount:recurrences,recurrenceAmongAssessedPercent:pct(recurrences,assessed),reasons};
 });
 return {cutoff:iso(cutoff),rows,futureEvaluationIds:later.filter(x=>x.at!==null&&x.at>cutoff).map(x=>x.recordId),unmatchedEvaluationIds:later.filter(x=>!cg.has(x.correctionId)).map(x=>x.recordId),notice:'Supplied evaluator labels for distinct later contexts only; no automatic correction, proficiency or learning assessment claim.'};
}
