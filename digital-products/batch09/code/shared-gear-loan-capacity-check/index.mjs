import {object,id,arr,row,one,int,interval,groups,duplicateSet} from '../common.mjs';
export function run(input){
 object(input);
 const pools=arr(input.pools,'pools').map(x=>{row(x,'pool row');return {poolId:id(x.poolId,'pool ID'),usableUnits:int(x.usableUnits,0,100000,'usable units')}});
 const loans=arr(input.loans,'loans').map(x=>{row(x,'loan row');return {loanId:id(x.loanId,'loan ID'),poolId:id(x.poolId,'pool ID'),...interval(x,'loan interval'),units:int(x.units,1,100000,'loan units'),status:one(x.status,['confirmed','requested','cancelled','unknown'],'loan status')}});
 const byPool=groups(pools,x=>x.poolId),byLoan=groups(loans,x=>x.poolId),duplicates=duplicateSet(loans,x=>x.loanId);
 const rows=[...byPool].map(([poolId,ps])=>{
  const records=byLoan.get(poolId)||[],reasons=[];
  if(ps.length!==1)reasons.push('duplicate-pool-id');
  if(records.some(x=>duplicates.has(x.loanId)))reasons.push('duplicate-loan-id');
  if(records.some(x=>x.status==='unknown'))reasons.push('unknown-loan-status');
  if(reasons.length)return {poolId,status:'hold',peakConfirmedUnits:null,minimumHeadroom:null,overCapacityIntervals:[],reasons};
  const capacity=ps[0].usableUnits,events=new Map();
  for(const x of records.filter(x=>x.status==='confirmed')){events.set(x.start,(events.get(x.start)||0)+x.units);events.set(x.end,(events.get(x.end)||0)-x.units)}
  const times=[...events.keys()].sort((a,b)=>a-b);let active=0,peak=0;const overCapacityIntervals=[];
  for(let i=0;i<times.length-1;i++){const t=times[i];active+=events.get(t);peak=Math.max(peak,active);if(active>capacity)overCapacityIntervals.push({start:new Date(t).toISOString(),end:new Date(times[i+1]).toISOString(),confirmedUnits:active,shortfall:active-capacity})}
  return {poolId,status:overCapacityIntervals.length?'over-capacity-review':'within-recorded-capacity',peakConfirmedUnits:peak,minimumHeadroom:capacity-peak,overCapacityIntervals,reasons:[]};
 });
 const unmatchedLoanIds=loans.filter(x=>!byPool.has(x.poolId)).map(x=>x.loanId);
 return {rows,unmatchedLoanIds,notice:'Confirmed supplied intervals [start,end) only; requested/cancelled loans excluded. Cannot reserve stock or certify physical availability.'};
}
