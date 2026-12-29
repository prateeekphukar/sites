import {object,row,arr,id,nullableInt,instant,optInstant,optText,groups,duplicateSet,iso,pct} from '../common.mjs';
export function run(input){
 object(input);const cutoff=instant(input.cutoff,'cutoff');
 const batches=arr(input.batches,'batches').map(x=>{row(x);return {batchId:id(x.batchId),planted:nullableInt(x.planted,0,1000000,'planted count'),startedAt:optInstant(x.startedAt,'started at'),evidence:optText(x.evidence,'start evidence')}});
 const obs=arr(input.observations,'observations').map(x=>{row(x);return {observationId:id(x.observationId),batchId:id(x.batchId),at:optInstant(x.at,'observed at'),cumulative:nullableInt(x.cumulative,0,1000000,'cumulative count'),evidence:optText(x.evidence,'observation evidence')}});
 const bm=groups(batches,x=>x.batchId),om=groups(obs,x=>x.batchId),dups=duplicateSet(obs,x=>x.observationId),refs=duplicateSet(obs.filter(x=>x.evidence),x=>x.evidence);
 const rows=[...bm].map(([batchId,bs])=>{
  const b=bs[0],all=om.get(batchId)||[],before=all.filter(x=>x.at!==null&&x.at<=cutoff).sort((a,b)=>a.at-b.at),reasons=[];
  if(bs.length!==1)reasons.push('duplicate-batch');
  if(b.planted===null||b.startedAt===null||b.startedAt>cutoff||!b.evidence)reasons.push('start-not-evidenced');
  if(all.some(x=>dups.has(x.observationId)))reasons.push('duplicate-observation');
  if(all.some(x=>x.evidence&&refs.has(x.evidence)))reasons.push('duplicate-observation-evidence');
  if(all.some(x=>x.at===null))reasons.push('unknown-observation-date');
  if(!before.length)reasons.push('no-cutoff-observation');
  if(new Set(before.map(x=>x.at)).size!==before.length)reasons.push('ambiguous-observation-timestamp');
  if(before.some(x=>x.cumulative===null||!x.evidence))reasons.push('observation-not-evidenced');
  if(before.some(x=>b.startedAt!==null&&x.at<b.startedAt))reasons.push('observation-before-start');
  if(before.some(x=>x.cumulative!==null&&b.planted!==null&&x.cumulative>b.planted))reasons.push('count-over-planted');
  if(before.some((x,i)=>i&&x.cumulative!==null&&before[i-1].cumulative!==null&&x.cumulative<before[i-1].cumulative))reasons.push('decreasing-cumulative-count');
  const latest=before.at(-1),count=reasons.length?null:latest.cumulative;
  return {batchId,status:reasons.length?'hold':'observation-recorded',planted:bs.length===1?b.planted:null,latestObservedAt:iso(latest?.at??null),recordedEmergence:count,observedPercent:count===null?null:pct(count,b.planted),reasons};
 });
 return {cutoff:iso(cutoff),rows,futureObservationIds:obs.filter(x=>x.at!==null&&x.at>cutoff).map(x=>x.observationId),unmatchedObservationIds:obs.filter(x=>!bm.has(x.batchId)).map(x=>x.observationId),notice:'Cumulative supplied emergence observations only; no viability, germination, health or growing recommendation.'};
}
