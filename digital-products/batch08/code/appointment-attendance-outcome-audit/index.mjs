import {object,id,arr,one,instant,interval,uniqueMap} from '../common.mjs';
export function run(input){
 object(input);const asOf=instant(input.asOf,'asOf'),rows=arr(input.appointments,'appointments',0,500).map(x=>({id:id(x.id),...interval(x),status:one(x.status,['completed','no-show','cancelled','unknown'],'status')}));
 uniqueMap(rows,x=>x.id);const completed=[],noShow=[],cancelled=[],future=[],unknown=[];
 for(const x of rows){const y={id:x.id,scheduledMinutes:Math.floor((x.end-x.start)/60000)};if(x.status==='cancelled')cancelled.push(y);else if(x.end>asOf)future.push({...y,recordedStatus:x.status});else if(x.status==='completed')completed.push(y);else if(x.status==='no-show')noShow.push(y);else unknown.push(y)}
 const sum=rows=>rows.reduce((n,x)=>n+x.scheduledMinutes,0),attendanceDenominator=completed.length+noShow.length;
 return {completed,noShow,cancelled,futureOrOngoing:future,unknown,totals:{completedCount:completed.length,noShowCount:noShow.length,attendanceDenominator,noShowRate:attendanceDenominator===0?null:noShow.length/attendanceDenominator,completedScheduledMinutes:sum(completed),noShowScheduledMinutes:sum(noShow),cancelledScheduledMinutes:sum(cancelled)},notice:'Uses supplied outcomes only; minutes are scheduled, not actual attendance, fees or revenue.'}
}
