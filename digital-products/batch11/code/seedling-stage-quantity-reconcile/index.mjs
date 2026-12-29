import {object,row,arr,id,nullableInt,instant,optInstant,optText,one,groups,duplicateSet,tuple,iso,pct} from '../common.mjs';
export function run(input){
 object(input);const openingAt=instant(input.openingAt,'opening at'),cutoff=instant(input.cutoff,'cutoff');if(openingAt>=cutoff)throw Error('opening at must precede cutoff');
 const opening=arr(input.opening,'opening').map(x=>{row(x);return {batchId:id(x.batchId),stage:id(x.stage),quantity:nullableInt(x.quantity,0,1000000,'opening quantity'),evidence:optText(x.evidence,'opening evidence')}});
 const events=arr(input.events,'events').map(x=>{row(x);return {eventId:id(x.eventId),batchId:id(x.batchId),from:id(x.from),to:optText(x.to,'to stage'),kind:one(x.kind,['transfer','loss','unknown'],'kind'),quantity:nullableInt(x.quantity,0,1000000,'event quantity'),at:optInstant(x.at,'event at'),evidence:optText(x.evidence,'event evidence')}});
 const snapshots=arr(input.snapshots,'snapshots').map(x=>{row(x);return {batchId:id(x.batchId),stage:id(x.stage),quantity:nullableInt(x.quantity,0,1000000,'snapshot quantity'),at:optInstant(x.at,'snapshot at'),evidence:optText(x.evidence,'snapshot evidence')}});
 const gm=groups(opening,x=>x.batchId),em=groups(events,x=>x.batchId),sm=groups(snapshots,x=>x.batchId),dup=duplicateSet(events,x=>x.eventId),ref=duplicateSet([...opening,...events,...snapshots].filter(x=>x.evidence),x=>x.evidence);
 const rows=[...gm].map(([batchId,os])=>{
  const all=em.get(batchId)||[],before=all.filter(x=>x.at!==null&&x.at<=cutoff).sort((a,b)=>a.at-b.at),ss=sm.get(batchId)||[],og=groups(os,x=>x.stage),sg=groups(ss,x=>x.stage),reasons=[];
  if([...og.values()].some(v=>v.length!==1))reasons.push('duplicate-opening-stage');
  if(os.some(x=>x.quantity===null||!x.evidence))reasons.push('opening-not-evidenced');
  if(all.some(x=>dup.has(x.eventId)))reasons.push('duplicate-event-id');
  if([...os,...all,...ss].some(x=>x.evidence&&ref.has(x.evidence)))reasons.push('duplicate-evidence');
  if(all.some(x=>x.at===null))reasons.push('unknown-event-date');
  if(new Set(before.map(x=>x.at)).size!==before.length)reasons.push('ambiguous-event-order');
  if(before.some(x=>x.at<=openingAt||x.quantity===null||x.quantity===0||!x.evidence||x.kind==='unknown'))reasons.push('event-not-evidenced');
  if(before.some(x=>!og.has(x.from)||x.kind==='transfer'&&(!x.to||!og.has(x.to)||x.from===x.to)||x.kind==='loss'&&x.to!==null))reasons.push('invalid-stage-transfer');
  if([...og.keys()].some(x=>!sg.has(x))||[...sg.keys()].some(x=>!og.has(x)))reasons.push('snapshot-stage-mismatch');
  if([...sg.values()].some(v=>v.length!==1))reasons.push('duplicate-snapshot-stage');
  if(ss.some(x=>x.quantity===null||x.at!==cutoff||!x.evidence))reasons.push('snapshot-not-evidenced-at-cutoff');
  const calculated=new Map(os.map(x=>[x.stage,x.quantity]));let lost=0;
  if(!reasons.length)for(const x of before){
   if(calculated.get(x.from)<x.quantity){reasons.push('event-overdraws-stage');break}
   calculated.set(x.from,calculated.get(x.from)-x.quantity);
   if(x.kind==='transfer')calculated.set(x.to,calculated.get(x.to)+x.quantity);else lost+=x.quantity;
  }
  const safe=!reasons.length,stages=[...og].map(([stage,opens])=>({stage,opening:opens.length===1?opens[0].quantity:null,expected:safe?calculated.get(stage):null,observed:(sg.get(stage)||[]).length===1?sg.get(stage)[0].quantity:null}));
  if(safe&&stages.some(x=>x.expected!==x.observed))reasons.push('snapshot-quantity-mismatch');
  return {batchId,status:reasons.length?'hold':'snapshot-matched',recordedLoss:safe?lost:null,stages,reasons};
 });
 const unmatchedEvents=events.filter(x=>!gm.has(x.batchId)).map(x=>x.eventId);
 return {openingAt:iso(openingAt),cutoff:iso(cutoff),rows,futureEventIds:events.filter(x=>x.at!==null&&x.at>cutoff).map(x=>x.eventId),unmatchedEvents,unmatchedSnapshotStages:snapshots.filter(x=>!gm.has(x.batchId)).map(x=>({batchId:x.batchId,stage:x.stage})),notice:'Quantity ledger only for counted seedlings in supplied records; no viability assessment or growing advice.'};
}
