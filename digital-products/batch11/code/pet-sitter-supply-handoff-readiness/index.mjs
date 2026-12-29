import {object,row,arr,id,nullableInt,instant,optInstant,optText,groups,duplicateSet,tuple,iso,pct,one} from '../common.mjs';
export function run(input){
 object(input);const cutoff=instant(input.cutoff,'cutoff');
 const windows=arr(input.windows,'windows').map(x=>{row(x);return {windowId:id(x.windowId),petId:id(x.petId),start:instant(x.start,'window start'),end:instant(x.end,'window end')}});
 const required=arr(input.required,'required').map(x=>{row(x);return {windowId:id(x.windowId),supplyId:id(x.supplyId),unit:id(x.unit),quantity:nullableInt(x.quantity,0,1000000,'required quantity'),instructionRef:optText(x.instructionRef,'owner reference')}});
 const received=arr(input.received,'received').map(x=>{row(x);return {recordId:id(x.recordId),windowId:id(x.windowId),supplyId:id(x.supplyId),unit:id(x.unit),quantity:nullableInt(x.quantity,0,1000000,'observed quantity'),at:optInstant(x.at,'observed at'),state:one(x.state,['received','unknown','missing'],'state'),evidence:optText(x.evidence,'handoff evidence')}});
 const key=x=>tuple(x.windowId,x.supplyId),wg=groups(windows,x=>x.windowId),qg=groups(required,key),rg=groups(received,key),dup=duplicateSet(received,x=>x.recordId),ref=duplicateSet(received.filter(x=>x.evidence),x=>x.evidence);
 const rows=[...qg].map(([k,qs])=>{
  const q=qs[0],ws=wg.get(q.windowId)||[],w=ws[0],rs=rg.get(k)||[],reasons=[];
  if(qs.length!==1)reasons.push('duplicate-requirement');
  if(ws.length!==1||w.start>=w.end)reasons.push('invalid-care-window');
  if(q.quantity===null||!q.instructionRef)reasons.push('requirement-not-evidenced');
  if(!rs.length)reasons.push('missing-handoff');
  if(rs.some(x=>dup.has(x.recordId)))reasons.push('duplicate-record');
  if(rs.some(x=>x.evidence&&ref.has(x.evidence)))reasons.push('duplicate-evidence');
  if(rs.some(x=>x.unit!==q.unit))reasons.push('unit-mismatch');
  if(rs.some(x=>x.quantity===null||x.state!=='received'||!x.evidence))reasons.push('receipt-not-evidenced');
  if(rs.some(x=>x.at===null||x.at>cutoff||w&&x.at>w.start))reasons.push('late-or-future-handoff');
  const total=reasons.length?null:rs.reduce((s,x)=>s+x.quantity,0);
  if(total!==null&&total!==q.quantity)reasons.push(total<q.quantity?'quantity-short':'quantity-excess');
  return {windowId:q.windowId,supplyId:q.supplyId,unit:q.unit,required:qs.length===1?q.quantity:null,recordedReceived:total,status:reasons.length?'hold':'handoff-recorded-match',reasons};
 });
 const unexpected=received.filter(x=>!qg.has(key(x))).map(x=>x.recordId);
 const windowReviews=[...wg].map(([windowId,ws])=>{let parts=rows.filter(x=>x.windowId===windowId);return {windowId,status:ws.length!==1||!parts.length||parts.some(x=>x.status==='hold')||received.some(x=>x.windowId===windowId&&!qg.has(key(x)))?'hold':'known-requirements-matched'}});
 return {cutoff:iso(cutoff),rows,windowReviews,unmatchedReceiptIds:unexpected,notice:'Owner-listed nonmedical supply handoff records only; no care, health, feeding or medication advice, physical availability guarantee or buying.'};
}
