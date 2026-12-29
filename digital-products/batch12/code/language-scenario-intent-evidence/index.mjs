import {object,row,arr,id,optText,one,groups,duplicateSet,tuple,pct} from '../common.mjs';
export function run(input){
 object(input);
 const requirements=arr(input.requirements,'requirements').map(x=>{row(x);return {scenarioId:id(x.scenarioId),revision:id(x.revision),intentId:id(x.intentId),reference:optText(x.reference,'intent rubric reference')}});
 const attempts=arr(input.attempts,'attempts').map(x=>{row(x);return {attemptId:id(x.attemptId),scenarioId:id(x.scenarioId),revision:id(x.revision),reference:optText(x.reference,'attempt reference')}});
 const evidence=arr(input.evidence,'evidence').map(x=>{row(x);return {recordId:id(x.recordId),attemptId:id(x.attemptId),scenarioId:id(x.scenarioId),revision:id(x.revision),intentId:id(x.intentId),outcome:one(x.outcome,['demonstrated','not-demonstrated','unassessed'],'outcome'),reference:optText(x.reference,'evaluator evidence')}});
 const req=groups(requirements,x=>tuple(x.scenarioId,x.revision,x.intentId)),am=groups(attempts,x=>x.attemptId),em=groups(evidence,x=>tuple(x.attemptId,x.intentId)),dups=duplicateSet(evidence,x=>x.recordId),refs=duplicateSet(evidence.filter(x=>x.reference),x=>x.reference);
 const rows=[...am].map(([attemptId,as])=>{
  const a=as[0],defs=[...req.values()].filter(xs=>xs[0].scenarioId===a.scenarioId&&xs[0].revision===a.revision),reasons=[],intents=[];
  if(as.length!==1||!a.reference)reasons.push('attempt-not-uniquely-evidenced');
  if(!defs.length)reasons.push('missing-versioned-rubric');
  for(const ds of defs){
   const d=ds[0],es=em.get(tuple(attemptId,d.intentId))||[],e=es[0],rr=[];
   if(ds.length!==1||!d.reference)rr.push('intent-not-uniquely-evidenced');
   if(es.length!==1)rr.push(es.length?'ambiguous-intent-evidence':'missing-intent-evidence');
   if(es.some(x=>dups.has(x.recordId)))rr.push('duplicate-record-id');
   if(es.some(x=>x.reference&&refs.has(x.reference)))rr.push('duplicate-evidence-reference');
   if(e){if(e.scenarioId!==a.scenarioId||e.revision!==a.revision)rr.push('scenario-version-mismatch');
    if(!e.reference||e.outcome==='unassessed')rr.push('outcome-not-assessed');}
   if(as.length!==1||!a.reference)rr.push('attempt-held');
   intents.push({intentId:d.intentId,status:rr.length?'hold':e.outcome,reasons:rr});
  }
  const unexpected=evidence.filter(x=>x.attemptId===attemptId&&!req.has(tuple(a.scenarioId,a.revision,x.intentId))).map(x=>x.recordId);
  if(unexpected.length)reasons.push('unexpected-intent-evidence');
  if(intents.some(x=>x.status==='hold'))reasons.push('intent-evidence-held');
  const n=intents.filter(x=>x.status==='demonstrated').length,assessed=intents.filter(x=>x.status!=='hold').length;
  return {attemptId,scenarioId:a.scenarioId,revision:a.revision,status:reasons.length?'hold':'required-intents-assessed',requiredIntentCount:intents.length,assessedCount:assessed,demonstratedCount:n,assessmentCoveragePercent:pct(assessed,intents.length),recordedDemonstrationPercent:pct(n,intents.length),intents,unexpectedRecordIds:unexpected,reasons};
 });
 return {rows,unmatchedEvidenceIds:evidence.filter(x=>!am.has(x.attemptId)).map(x=>x.recordId),notice:'Recorded evidence against one supplied versioned scenario only; no language proficiency, grading or skill certification.'};
}
