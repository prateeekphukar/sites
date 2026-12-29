import {object,arr,row,id,ids,one,optText,nullableInt,groups,duplicateSet,tuple,pct} from '../common.mjs';
const amount=(x,k)=>nullableInt(x,0,10000000000,k);
const currency=x=>{const c=id(x,'currency');if(!/^[A-Z]{3}$/.test(c))throw Error('currency must be a supplied three-letter uppercase code');return c};
export function run(input){
 object(input);
 const obligations=arr(input.obligations,'obligations').map(x=>{row(x);return {memberId:id(x.memberId),period:id(x.period),currency:currency(x.currency),state:one(x.state,['due','waived','exempt','unknown'],'obligation state'),dueMinor:amount(x.dueMinor,'due amount'),evidence:optText(x.evidence,'obligation evidence')}});
 const receipts=arr(input.receipts,'receipts').map(x=>{row(x);return {receiptId:id(x.receiptId),memberId:id(x.memberId),currency:currency(x.currency),periods:ids(x.periods,'receipt periods'),totalMinor:amount(x.totalMinor,'receipt amount'),state:one(x.state,['confirmed','unknown','reversed'],'receipt state'),evidence:optText(x.evidence,'receipt evidence')}});
 const allocations=arr(input.allocations,'allocations').map(x=>{row(x);return {allocationId:id(x.allocationId),receiptId:id(x.receiptId),memberId:id(x.memberId),period:id(x.period),currency:currency(x.currency),amountMinor:amount(x.amountMinor,'allocation amount')}});
 const key=x=>tuple(x.memberId,x.period,x.currency),om=groups(obligations,key),rm=groups(receipts,x=>x.receiptId),am=groups(allocations,key),byReceipt=groups(allocations,x=>x.receiptId);
 const duplicateAlloc=duplicateSet(allocations,x=>x.allocationId),duplicateRefs=duplicateSet(receipts.filter(x=>x.evidence),x=>x.evidence),receiptReviews=new Map;
 for(const rid of new Set([...rm.keys(),...byReceipt.keys()])){
  const rs=rm.get(rid)||[],r=rs[0],als=byReceipt.get(rid)||[],reasons=[];
  if(rs.length!==1)reasons.push('missing-or-duplicate-receipt');
  if(r&&(r.state!=='confirmed'||r.totalMinor===null||!r.evidence||!r.periods.length))reasons.push('receipt-not-confirmed');
  if(r&&r.evidence&&duplicateRefs.has(r.evidence))reasons.push('duplicate-receipt-evidence');
  if(als.some(a=>duplicateAlloc.has(a.allocationId)))reasons.push('duplicate-allocation-id');
  if(als.some(a=>a.amountMinor===null))reasons.push('unknown-allocation-amount');
  if(als.some(a=>!om.has(key(a))))reasons.push('allocation-to-unregistered-obligation');
  if(als.some(a=>om.get(key(a))?.length>1))reasons.push('allocation-to-ambiguous-obligation');
  if(als.some(a=>r&&(a.memberId!==r.memberId||a.currency!==r.currency)))reasons.push('member-or-currency-mismatch');
  if(als.some(a=>r&&!r.periods.includes(a.period)))reasons.push('receipt-period-mismatch');
  const known=als.every(a=>a.amountMinor!==null)?als.reduce((s,a)=>s+a.amountMinor,0):null;
  if(r&&known!==null&&r.totalMinor!==null&&known>r.totalMinor)reasons.push('receipt-overallocated');
  const leftover=reasons.length||!r||known===null||r.totalMinor===null?null:r.totalMinor-known;
  receiptReviews.set(rid,{receiptId:rid,status:reasons.length?'hold':'receipt-allocation-recorded',unallocatedMinor:leftover,reasons});
 }
 const rows=[...om].map(([k,os])=>{
  const o=os[0],als=am.get(k)||[],reasons=[];
  if(os.length!==1)reasons.push('duplicate-obligation');
  if(o.state==='unknown'||o.dueMinor===null||!o.evidence)reasons.push('obligation-not-evidenced');
  if(o.state==='due'&&o.dueMinor===0||['waived','exempt'].includes(o.state)&&o.dueMinor!==0)reasons.push('invalid-obligation-amount');
  if(als.some(a=>receiptReviews.get(a.receiptId).status==='hold'))reasons.push('receipt-allocation-held');
  let paid=reasons.length?null:als.reduce((s,a)=>s+a.amountMinor,0),status='hold';
  if(!reasons.length){
   if(['waived','exempt'].includes(o.state)){if(paid!==0){reasons.push('allocation-to-waived-or-exempt');paid=null}else status=o.state+'-recorded'}
   else status=paid===o.dueMinor?'exact-recorded':paid===0?'no-allocation-recorded':paid<o.dueMinor?'partial-recorded':'over-recorded';
  }
  return {memberId:o.memberId,period:o.period,currency:o.currency,dueMinor:os.length===1?o.dueMinor:null,confirmedAllocatedMinor:paid,status,reasons};
 });
 const n=rows.filter(x=>['exact-recorded','waived-recorded','exempt-recorded'].includes(x.status)).length;
 const unmatchedAllocationIds=allocations.filter(x=>!om.has(key(x))).map(x=>x.allocationId);
 return {rows,receiptReviews:[...receiptReviews.values()],obligationCount:rows.length,recordedReconciled:n,reconciledPercent:pct(n,rows.length),unmatchedAllocationIds,notice:'Record review only, in supplied integer minor units; do not combine currencies. No charge, collection, tax, financial advice or access decision.'};
}
