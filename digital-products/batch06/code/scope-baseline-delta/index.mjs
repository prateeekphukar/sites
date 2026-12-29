import {object,str,id,version,arr,int,uniqueMap} from '../common.mjs';
function snapshot(x,label){
 const s=object(x,label);
 const v=version(s.version,label+' version');
 const items=arr(s.items,label+' items').map(raw=>{
  const i=object(raw,label+' item');
  return {id:id(i.id),title:str(i.title,'title',200),quantity:int(i.quantity,0,1000000,'quantity'),unit:str(i.unit,'unit',50),deliverable:str(i.deliverable,'deliverable',1000)};
 });
 return {version:v,items:uniqueMap(items,i=>i.id)};
}
export function run(input){
 const x=object(input),b=snapshot(x.baseline,'baseline'),p=snapshot(x.proposed,'proposed');
 const added=[],removed=[],modified=[],unchanged=[];
 for(const [id,old] of b.items){
   const item=p.items.get(id);
   if(!item){removed.push(old);continue}
   const changes=[];
   for(const field of ['title','quantity','unit','deliverable'])if(old[field]!==item[field])changes.push({field,before:old[field],after:item[field]});
   if(changes.length)modified.push({id,changes,quantityDelta:old.unit===item.unit?item.quantity-old.quantity:null});
   else unchanged.push(id);
 }
 for(const [id,item] of p.items)if(!b.items.has(id))added.push(item);
 const count=added.length+removed.length+modified.length;
 return {status:count&&b.version===p.version?'hold-reused-version':count?'scope-delta-review':'no-listed-content-delta',baselineVersion:b.version,proposedVersion:p.version,added,removed,modified,unchangedIds:unchanged,changedItemCount:count,note:'Exact listed fields compared after trimming; quantities are whole units, and a delta is only reported within the same unit. No contract interpretation, pricing or change approval.'}
}
