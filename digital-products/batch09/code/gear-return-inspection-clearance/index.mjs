import {object,id,arr,row,one,int,optText,nullableInt,groups,duplicateSet} from '../common.mjs';
export function run(input){
 object(input);
 const checkouts=arr(input.checkouts,'checkouts').map(x=>{row(x,'checkout row');return {loanId:id(x.loanId,'loan ID'),componentId:id(x.componentId,'component ID'),expectedUnits:int(x.expectedUnits,1,100000,'expected units')}});
 const returns=arr(input.returns,'returns').map(x=>{row(x,'return row');return {returnId:id(x.returnId,'return ID'),loanId:id(x.loanId,'loan ID'),componentId:id(x.componentId,'component ID'),returnedUnits:nullableInt(x.returnedUnits,0,100000,'returned units'),inspection:one(x.inspection,['ready-recorded','damage-recorded','not-inspected','unknown'],'inspection'),inspectionRef:optText(x.inspectionRef,'inspection reference')}});
 // Use JSON encoding of composite identifiers to prevent delimiter collisions.
 const key=x=>JSON.stringify([x.loanId,x.componentId]),co=groups(checkouts,key),rs=groups(returns,key),dup=duplicateSet(returns,x=>x.returnId),refs=duplicateSet(returns.filter(x=>x.inspectionRef),x=>x.inspectionRef);
 const rows=[...co].map(([k,cs])=>{
  const c=cs[0],ret=rs.get(k)||[],reasons=[];
  if(cs.length!==1)reasons.push('duplicate-checkout-component');
  if(!ret.length)reasons.push('no-return-record');
  if(ret.some(x=>dup.has(x.returnId)))reasons.push('duplicate-return-id');
  if(ret.some(x=>x.inspectionRef&&refs.has(x.inspectionRef)))reasons.push('duplicate-inspection-reference');
  if(ret.some(x=>x.returnedUnits===null))reasons.push('unknown-return-quantity');
  if(ret.some(x=>x.inspection!=='ready-recorded'))reasons.push('inspection-not-recorded-ready');
  if(ret.some(x=>!x.inspectionRef))reasons.push('missing-inspection-reference');
  const total=cs.length!==1||!ret.length||ret.some(x=>dup.has(x.returnId)||x.returnedUnits===null)?null:ret.reduce((n,x)=>n+x.returnedUnits,0);
  if(total!==null&&total!==c.expectedUnits)reasons.push(total<c.expectedUnits?'missing-units':'excess-units');
  return {loanId:c.loanId,componentId:c.componentId,status:reasons.length?'hold':'recorded-complete-review',returnedUnits:total,reasons};
 });
 const unmatchedReturnIds=returns.filter(x=>!co.has(key(x))).map(x=>x.returnId);
 const loanReviews=[...groups(rows,x=>x.loanId)].map(([loanId,parts])=>({loanId,status:parts.some(x=>x.status==='hold')||returns.some(x=>x.loanId===loanId&&!co.has(key(x)))?'hold':'recorded-complete-review'}));
 return {rows,loanReviews,unmatchedReturnIds,notice:'Record-completeness check only; requires qualified human inspection, does not certify safety or authorize reuse.'}
}
