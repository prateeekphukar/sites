import {object,id,str,arr,date,one,uniqueMap} from '../common.mjs';
export function run(input){
 object(input);const asOf=date(input.asOf,'asOf');
 const rows=arr(input.items,'items',0,500).map(x=>{object(x);if(typeof x.quantity!=='number'||!Number.isFinite(x.quantity)||x.quantity<0||x.quantity>1e9)throw Error('quantity must be finite from 0 through 1e9');const labelDate=x.labelDate==null?null:date(x.labelDate,'labelDate');return {id:id(x.id),name:str(x.name,'name'),quantity:x.quantity,unit:str(x.unit,'unit',40),labelType:one(x.labelType,['best-before','use-by','other','unknown'],'labelType'),labelDate}});
 uniqueMap(rows,x=>x.id);
 const dated=rows.filter(x=>x.quantity>0&&x.labelDate&&x.labelType!=='unknown').sort((a,b)=>a.labelDate.localeCompare(b.labelDate)||a.id.localeCompare(b.id)).map(x=>({...x,daysRelativeToAsOf:(Date.parse(x.labelDate)-Date.parse(asOf))/86400000})); 
 const unknown=rows.filter(x=>x.quantity>0&&(!x.labelDate||x.labelType==='unknown'));
 return {asOf,labelDateReviewOrder:dated,unknownLabelReview:unknown,zeroQuantityIds:rows.filter(x=>x.quantity===0).map(x=>x.id),notice:'Sorts recorded labels for review; no conclusion about safety, edibility, spoilage, or disposal.'}
}
