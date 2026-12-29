import {object,id,arr,row,one,int,date,nullableInt,groups,duplicateSet} from '../common.mjs';
export function run(input){
 object(input);
 const readings=arr(input.readings,'readings').map(x=>{row(x,'reading');return {readingId:id(x.readingId,'reading ID'),meterId:id(x.meterId,'meter ID'),unit:id(x.unit,'unit'),day:date(x.day,'reading day'),value:nullableInt(x.value,0,1000000000000,'reading value'),kind:one(x.kind,['actual','estimated','unknown'],'reading kind')}});
 const reports=arr(input.reports,'reports').map(x=>{row(x,'report');return {reportId:id(x.reportId,'report ID'),meterId:id(x.meterId,'meter ID'),unit:id(x.unit,'unit'),startDay:date(x.startDay,'start day'),endDay:date(x.endDay,'end day'),reportedUsage:nullableInt(x.reportedUsage,0,1000000000000,'reported usage'),tolerance:int(x.tolerance,0,1000000000000,'tolerance')}});
 const rk=(m,u,d)=>JSON.stringify([m,u,d]),byReading=groups(readings,x=>rk(x.meterId,x.unit,x.day)),rd=duplicateSet(readings,x=>x.readingId),pd=duplicateSet(reports,x=>x.reportId),periodDuplicates=duplicateSet(reports,x=>JSON.stringify([x.meterId,x.unit,x.startDay,x.endDay]));
 const rows=reports.map(p=>{
  const b=byReading.get(rk(p.meterId,p.unit,p.startDay))||[],e=byReading.get(rk(p.meterId,p.unit,p.endDay))||[],reasons=[];
  if(pd.has(p.reportId))reasons.push('duplicate-report-id');
  if(periodDuplicates.has(JSON.stringify([p.meterId,p.unit,p.startDay,p.endDay])))reasons.push('duplicate-reported-period');
  if(p.startDay>=p.endDay)reasons.push('invalid-period');
  if(b.length!==1)reasons.push(b.length?'duplicate-start-boundary':'missing-exact-start-reading');
  if(e.length!==1)reasons.push(e.length?'duplicate-end-boundary':'missing-exact-end-reading');
  if([...b,...e].some(x=>rd.has(x.readingId)))reasons.push('duplicate-reading-id');
  if([...b,...e].some(x=>x.kind!=='actual'||x.value===null))reasons.push('reading-not-actual-known');
  if(p.reportedUsage===null)reasons.push('unknown-reported-usage');
  if(b.length===1&&e.length===1&&b[0].value!==null&&e[0].value!==null&&e[0].value<b[0].value)reasons.push('negative-change-reset-or-rollover-review');
  if(reasons.length)return {reportId:p.reportId,status:'hold',observedUsage:null,delta:null,reasons};
  const observedUsage=e[0].value-b[0].value,delta=observedUsage-p.reportedUsage;
  return {reportId:p.reportId,status:Math.abs(delta)>p.tolerance?'discrepancy-review':'within-entered-tolerance',observedUsage,delta,reasons:[]};
 });
 return {rows,totals:{compared:rows.filter(x=>x.status!=='hold').length,discrepancies:rows.filter(x=>x.status==='discrepancy-review').length,held:rows.filter(x=>x.status==='hold').length},notice:'Same meter, unit and exact date boundaries only; use integer subunits consistently. No tariff, billing, financial or legal determination.'}
}
