import {object,arr,row,id,instant,optInstant,optText,one,groups,duplicateSet,iso,pct} from '../common.mjs';
export function run(input){
 object(input);const cutoff=instant(input.cutoff,'cutoff');
 const roster=arr(input.roster,'roster').map(x=>{row(x);return {memberId:id(x.memberId),status:one(x.status,['active','paused','left','unknown'],'roster status'),asOf:optInstant(x.asOf,'snapshot as of'),evidence:optText(x.evidence,'snapshot evidence')}});
 const events=arr(input.events,'events').map(x=>{row(x);return {eventId:id(x.eventId),memberId:id(x.memberId),at:optInstant(x.at,'event at'),event:one(x.event,['join','active','pause','resume','leave','unknown'],'event state'),evidence:optText(x.evidence,'event evidence')}});
 const rm=groups(roster,x=>x.memberId),em=groups(events,x=>x.memberId),dups=duplicateSet(events,x=>x.eventId),refs=duplicateSet(events.filter(x=>x.evidence),x=>x.evidence);
 const rows=[...new Set([...rm.keys(),...em.keys()])].map(memberId=>{
  const rs=rm.get(memberId)||[],r=rs[0],ev=em.get(memberId)||[],due=ev.filter(x=>x.at!==null&&x.at<=cutoff).sort((a,b)=>a.at-b.at),reasons=[];
  if(rs.length!==1)reasons.push(rs.length?'duplicate-roster-member':'missing-roster-member');
  if(r&&(r.asOf!==cutoff||r.status==='unknown'||!r.evidence))reasons.push('snapshot-not-evidenced-at-cutoff');
  if(ev.some(x=>dups.has(x.eventId)))reasons.push('duplicate-event-id');
  if(ev.some(x=>x.evidence&&refs.has(x.evidence)))reasons.push('duplicate-event-evidence');
  if(ev.some(x=>x.at===null))reasons.push('unknown-event-date');
  if(due.some(x=>!x.evidence||x.event==='unknown'))reasons.push('event-not-evidenced');
  if(new Set(due.map(x=>x.at)).size!==due.length)reasons.push('ambiguous-equal-time-events');
  let state=null;
  if(!due.length)reasons.push('no-cutoff-history');
  if(!reasons.some(x=>['duplicate-event-id','duplicate-event-evidence','unknown-event-date','event-not-evidenced','ambiguous-equal-time-events','no-cutoff-history'].includes(x))){
   for(const x of due){
    if(x.event==='join'&&state===null)state='active';
    else if(x.event==='active'&&state==='active')state='active';
    else if(x.event==='pause'&&state==='active')state='paused';
    else if(x.event==='resume'&&state==='paused')state='active';
    else if(x.event==='leave'&&(state==='active'||state==='paused'))state='left';
    else{reasons.push('invalid-transition');state=null;break}
   }
  }
  if(state!==null&&r&&r.status!==state)reasons.push('roster-state-mismatch');
  return {memberId,rosterStatus:rs.length===1?r.status:null,effectiveStatus:state,latestEventAt:due.length?iso(due[due.length-1].at):null,status:reasons.length?'hold':'snapshot-matched',reasons};
 });
 const futureEventIds=events.filter(x=>x.at!==null&&x.at>cutoff).map(x=>x.eventId),n=rows.filter(x=>x.status==='snapshot-matched').length;
 return {cutoff:iso(cutoff),rows,memberCount:rows.length,snapshotMatched:n,matchedPercent:pct(n,rows.length),futureEventIds,notice:'As-of record reconciliation only. No inference from dues, attendance or payment, no membership access enforcement.'};
}
