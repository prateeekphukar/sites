import {object,arr,row,id,bool,int,instant,optInstant,optText,one,groups,duplicateSet,iso,pct} from '../common.mjs';
export function run(input){
 object(input);const cutoff=instant(input.cutoff,'cutoff');
 const sources=arr(input.sources,'sources').map(x=>{row(x);return {sourceId:id(x.sourceId),required:bool(x.required,'required'),maxAgeMinutes:int(x.maxAgeMinutes,0,525600,'maximum age minutes')}});
 const events=arr(input.refreshes,'refreshes').map(x=>{row(x);return {eventId:id(x.eventId),sourceId:id(x.sourceId),at:optInstant(x.at,'refresh at'),state:one(x.state,['success','failed','unknown'],'state'),evidence:optText(x.evidence,'evidence')}});
 const sm=groups(sources,x=>x.sourceId),em=groups(events,x=>x.sourceId),dup=duplicateSet(events,x=>x.eventId),eref=duplicateSet(events.filter(x=>x.evidence),x=>x.evidence);
 const rows=[...sm].map(([sourceId,ss])=>{
  const s=ss[0],ev=em.get(sourceId)||[],due=ev.filter(x=>x.at!==null&&x.at<=cutoff),reasons=[];
  if(ss.length!==1)reasons.push('duplicate-source');
  if(ev.some(x=>dup.has(x.eventId)))reasons.push('duplicate-event');
  if(ev.some(x=>x.evidence&&eref.has(x.evidence)))reasons.push('duplicate-evidence');
  if(ev.some(x=>x.at===null))reasons.push('unknown-timestamp');
  if(ev.some(x=>x.at!==null&&x.at>cutoff))reasons.push('future-event');
  const latest=due.length?Math.max(...due.map(x=>x.at)):null,le=due.filter(x=>x.at===latest);
  if(!le.length)reasons.push('no-cutoff-record');
  if(le.length>1)reasons.push('ambiguous-latest');
  if(le.length===1&&le[0].state!=='success')reasons.push(le[0].state==='failed'?'latest-failed':'latest-unknown');
  if(le.length===1&&!le[0].evidence)reasons.push('missing-evidence');
  const asOf=le.length===1&&le[0].state==='success'&&le[0].evidence?latest:null;
  const age=asOf===null?null:(cutoff-asOf)/60000;
  if(age!==null&&age>s.maxAgeMinutes)reasons.push('stale');
  return {sourceId,required:ss.length===1?s.required:null,status:reasons.length?'hold':'fresh-recorded',latestEventAt:iso(latest),successfulAgeMinutes:age,reasons};
 });
 const required=rows.filter(x=>x.required===true||x.required===null),fresh=required.filter(x=>x.status==='fresh-recorded').length;
 const unexpectedEventIds=events.filter(x=>!sm.has(x.sourceId)).map(x=>x.eventId);
 return {cutoff:iso(cutoff),rows,requiredCount:required.length,requiredFresh:fresh,requiredFreshPercent:pct(fresh,required.length),optionalCount:rows.filter(x=>x.required===false).length,unexpectedEventIds,gate:required.length>0&&fresh===required.length&&!unexpectedEventIds.length?'review-ready':'hold',notice:'Supplied logs only; freshness does not prove completeness or correctness. No live connectivity.'};
}
