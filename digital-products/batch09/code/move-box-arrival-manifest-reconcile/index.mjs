import {object,id,arr,optText,one,row,groups,duplicateSet,distinct} from '../common.mjs';
export function run(input){
 object(input);
 const dispatch=arr(input.dispatch,'dispatch').map(x=>{row(x,'dispatch row');return {boxId:id(x.boxId,'box ID'),destinationRoom:optText(x.destinationRoom,'destination room'),state:one(x.state,['dispatched','packed','unknown'],'dispatch state')}});
 const arrivals=arr(input.arrivals,'arrivals').map(x=>{row(x,'arrival row');return {boxId:id(x.boxId,'box ID'),actualRoom:optText(x.actualRoom,'actual room'),receiptRef:optText(x.receiptRef,'receipt reference')}});
 const ds=groups(dispatch,x=>x.boxId),as=groups(arrivals,x=>x.boxId);
 const duplicateReceipts=duplicateSet(arrivals.filter(x=>x.receiptRef),x=>x.receiptRef);
 const rows=distinct([...ds.keys(),...as.keys()]).map(boxId=>{
  const d=ds.get(boxId)||[],a=as.get(boxId)||[];
  const reasons=[];
  if(d.length>1)reasons.push('duplicate-dispatch');
  if(a.length>1)reasons.push('duplicate-arrival');
  if(a.some(x=>x.receiptRef&&duplicateReceipts.has(x.receiptRef)))reasons.push('duplicate-receipt-reference');
  if(a.some(x=>!x.receiptRef))reasons.push('missing-receipt-reference');
  if(d.some(x=>!x.destinationRoom))reasons.push('missing-destination-room');
  if(a.some(x=>!x.actualRoom))reasons.push('missing-arrival-room');
  if(reasons.length)return {boxId,status:'hold',reasons};
  if(!d.length)return {boxId,status:'unexpected',reasons:['not-in-dispatch-manifest']};
  if(d[0].state!=='dispatched')return {boxId,status:'hold',reasons:['dispatch-not-confirmed']};
  if(!a.length)return {boxId,status:'missing',reasons:['no-arrival-record']};
  if(d[0].destinationRoom!==a[0].actualRoom)return {boxId,status:'wrong-room',reasons:['destination-room-mismatch']};
  return {boxId,status:'matched-records',reasons:[]};
 });
 const count=s=>rows.filter(x=>x.status===s).length;
 return {rows,totals:{uniqueBoxIds:rows.length,matched:count('matched-records'),missing:count('missing'),unexpected:count('unexpected'),wrongRoom:count('wrong-room'),held:count('hold')},notice:'Recorded manifest reconciliation only; matched evidence is not proof of physical delivery.'};
}
