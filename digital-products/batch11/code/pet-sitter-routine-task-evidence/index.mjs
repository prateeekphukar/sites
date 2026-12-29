import {object,row,arr,id,instant,optInstant,optText,one,groups,duplicateSet,tuple,iso,pct} from '../common.mjs';
export function run(input){
 object(input);const cutoff=instant(input.cutoff,'cutoff');
 const tasks=arr(input.tasks,'tasks').map(x=>{row(x);return {taskId:id(x.taskId),petId:id(x.petId),windowId:id(x.windowId),routine:one(x.routine,['check-in-note','play-record','tidy-record','owner-defined-nonmedical'],'routine'),start:instant(x.start,'task start'),end:instant(x.end,'task end'),instructionRef:optText(x.instructionRef,'owner instruction reference')}});
 const records=arr(input.records,'records').map(x=>{row(x);return {recordId:id(x.recordId),taskId:id(x.taskId),petId:id(x.petId),windowId:id(x.windowId),state:one(x.state,['completed','not-completed','unknown'],'state'),at:optInstant(x.at,'record at'),evidence:optText(x.evidence,'task evidence')}});
 const tg=groups(tasks,x=>x.taskId),rg=groups(records,x=>x.taskId),dup=duplicateSet(records,x=>x.recordId),ref=duplicateSet(records.filter(x=>x.evidence),x=>x.evidence);
 const rows=[...tg].map(([taskId,ts])=>{
  const t=ts[0],rs=rg.get(taskId)||[],r=rs[0],reasons=[];
  if(ts.length!==1)reasons.push('duplicate-task');
  if(t.start>=t.end||!t.instructionRef)reasons.push('invalid-window-or-instruction');
  if(rs.length!==1)reasons.push(rs.length?'ambiguous-task-record':'missing-task-record');
  if(rs.some(x=>dup.has(x.recordId)))reasons.push('duplicate-record');
  if(rs.some(x=>x.evidence&&ref.has(x.evidence)))reasons.push('duplicate-evidence');
  if(r){if(r.petId!==t.petId||r.windowId!==t.windowId)reasons.push('pet-or-window-mismatch');
   if(r.state!=='completed'||!r.evidence)reasons.push('completion-not-evidenced');
   if(r.at===null||r.at<t.start||r.at>=t.end||r.at>cutoff)reasons.push('record-outside-window-or-cutoff');}
  const due=ts.some(x=>x.end<=cutoff),recorded=!reasons.length;
  return {taskId,petId:t.petId,windowId:t.windowId,dueAtCutoff:due,status:recorded?'completion-recorded':!due&&!rs.length&&ts.length===1&&!reasons.includes('invalid-window-or-instruction')?'not-yet-due':'hold',reasons:!due&&!rs.length&&ts.length===1&&!reasons.includes('invalid-window-or-instruction')?[]:reasons};
 });
 const due=rows.filter(x=>x.dueAtCutoff),n=due.filter(x=>x.status==='completion-recorded').length;
 return {cutoff:iso(cutoff),rows,dueTaskCount:due.length,dueCompletionRecorded:n,dueEvidencePercent:pct(n,due.length),unmatchedRecordIds:records.filter(x=>!tg.has(x.taskId)).map(x=>x.recordId),notice:'Owner-defined nonmedical routine records only. No animal health, feeding, medication, training or care recommendations.'};
}
