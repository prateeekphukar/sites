import {object,id,arr,optText,one,row,groups,duplicateSet,instant} from '../common.mjs';
export function run(input){
 object(input);
 const items=arr(input.items,'items').map(x=>id(x,'item ID'));
 const itemDuplicates=duplicateSet(items,x=>x);
 const evidence=arr(input.evidence,'evidence').map(x=>{row(x,'evidence row');return {itemId:id(x.itemId,'item ID'),phase:one(x.phase,['before','after'],'phase'),ref:optText(x.ref,'evidence reference'),recordedAt:x.recordedAt==null?null:instant(x.recordedAt,'recorded at'),condition:one(x.condition,['undamaged-recorded','wear-recorded','damage-recorded','unknown'],'recorded condition')}});
 const refs=duplicateSet(evidence.filter(x=>x.ref),x=>x.ref),byItem=groups(evidence,x=>x.itemId);
 const rows=[...new Set(items)].map(itemId=>{
  const related=byItem.get(itemId)||[],b=related.filter(x=>x.phase==='before'),a=related.filter(x=>x.phase==='after'),reasons=[];
  if(itemDuplicates.has(itemId))reasons.push('duplicate-item-id');
  if(b.length!==1)reasons.push(b.length?'multiple-before':'missing-before');
  if(a.length!==1)reasons.push(a.length?'multiple-after':'missing-after');
  if(related.some(x=>!x.ref))reasons.push('missing-reference');
  if(related.some(x=>x.ref&&refs.has(x.ref)))reasons.push('reused-reference');
  if(related.some(x=>x.recordedAt===null))reasons.push('missing-recorded-time');
  if(related.some(x=>x.condition==='unknown'))reasons.push('unknown-condition');
  if(b.length===1&&a.length===1&&b[0].recordedAt!==null&&a[0].recordedAt!==null&&a[0].recordedAt<=b[0].recordedAt)reasons.push('non-increasing-evidence-time');
  if(reasons.length)return {itemId,status:'hold',reasons};
  return {itemId,status:b[0].condition===a[0].condition?'same-recorded-condition':'condition-change-review',beforeCondition:b[0].condition,afterCondition:a[0].condition,reasons:[]}
 });
 const unrelated=[...byItem.keys()].filter(x=>!items.includes(x));
 const comparable=rows.filter(x=>x.status!=='hold').length;
 return {rows,unrelatedEvidenceItemIds:unrelated,totals:{eligiblePairs:comparable,changed:rows.filter(x=>x.status==='condition-change-review').length,held:rows.length-comparable,coverage:rows.length===0?null:comparable/rows.length},notice:'Compares supplied record labels, not item photos, damage cause, responsibility, or insurance evidence sufficiency.'}
}
