import {object,id,arr,int,one,uniqueMap} from '../common.mjs';
export function run(input){
 object(input);const packageId=id(input.packageId),allowance=int(input.allowance,0,1000000,'allowance'),rows=arr(input.sessions,'sessions',0,500).map(x=>{object(x);return {id:id(x.id),packageId:id(x.packageId),units:int(x.units,1,1000000,'units'),status:one(x.status,['completed','pending','voided'],'status')}});
 uniqueMap(rows,x=>x.id);
 const related=rows.filter(x=>x.packageId===packageId),completed=related.filter(x=>x.status==='completed'),pending=related.filter(x=>x.status==='pending'),voided=related.filter(x=>x.status==='voided'),consumed=completed.reduce((n,x)=>n+x.units,0),issues=[];
 if(pending.length)issues.push('pending-sessions');if(voided.length)issues.push('voided-sessions-review');if(consumed>allowance)issues.push('allowance-exceeded');
 return {packageId,allowance,completedUnits:consumed,recordedBalance:allowance-consumed,completedIds:completed.map(x=>x.id),pendingIds:pending.map(x=>x.id),voidedIds:voided.map(x=>x.id),unrelatedIds:rows.filter(x=>x.packageId!==packageId).map(x=>x.id),status:issues.length?'hold':'recorded-units-reconciled',issues,notice:'Whole recorded session units only, no bill, refund, payment, or entitlement decision.'}
}
