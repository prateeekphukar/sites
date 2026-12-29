import {object,id,int,arr,instant,uniqueMap} from '../common.mjs';
export function run(input){
 object(input);const asOf=instant(input.asOf,'asOf'),deadline=instant(input.deadline,'deadline'),remainingMinutes=int(input.remainingMinutes,0,525600,'remainingMinutes');
 const rows=arr(input.slots,'slots',0,500).map(x=>{object(x);const start=instant(x.start,'start'),end=instant(x.end,'end');if(end<=start)throw Error('slot end must exceed start');return {id:id(x.id),start,end}}).sort((a,b)=>a.start-b.start);
 uniqueMap(rows,x=>x.id);for(let i=1;i<rows.length;i++)if(rows[i].start<rows[i-1].end)throw Error('overlapping usable slots');
 const included=rows.map(x=>{const start=Math.max(x.start,asOf),end=Math.min(x.end,deadline);return {id:x.id,usableMinutes:Math.max(0,Math.floor((end-start)/60000))}});
 const usableMinutes=included.reduce((s,x)=>s+x.usableMinutes,0);
 return {deadlineUTC:new Date(deadline).toISOString(),remainingMinutes,usableMinutes,shortfallMinutes:Math.max(0,remainingMinutes-usableMinutes),surplusMinutes:Math.max(0,usableMinutes-remainingMinutes),status:deadline<asOf?'deadline-past':remainingMinutes<=usableMinutes?'capacity-listed':'shortfall',slots:included,notice:'Only explicitly entered time blocks; no assignment completion or grade prediction.'}
}
