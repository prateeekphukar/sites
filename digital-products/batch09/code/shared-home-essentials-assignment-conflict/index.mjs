import {object,id,arr,optText,one,row,groups,duplicateSet,int,distinct} from '../common.mjs';
export function run(input){
 object(input);
 const needs=arr(input.needs,'needs').map(x=>{row(x,'need row');const scope=one(x.scope,['shared','personal'],'scope');return {itemId:id(x.itemId,'item ID'),scope,required:int(x.required,1,100000,'required quantity'),owner:optText(x.owner,'assigned owner')}});
 const commitments=arr(input.commitments,'commitments').map(x=>{row(x,'commitment row');return {commitmentId:id(x.commitmentId,'commitment ID'),itemId:id(x.itemId,'item ID'),owner:optText(x.owner,'commitment owner'),quantity:int(x.quantity,1,100000,'commitment quantity'),status:one(x.status,['committed','planned','cancelled','unknown'],'commitment status')}});
 const byNeed=groups(needs,x=>x.itemId),byItem=groups(commitments,x=>x.itemId),duplicates=duplicateSet(commitments,x=>x.commitmentId);
 const rows=[...byNeed].map(([itemId,ns])=>{
  const cs=byItem.get(itemId)||[];
  if(ns.length!==1)return {itemId,status:'hold',committedQuantity:null,reasons:['duplicate-need-id']};
  const n=ns[0];
  if(n.scope==='personal')return {itemId,status:'personal-excluded',committedQuantity:null,reasons:[]};
  const active=cs.filter(x=>x.status==='committed'),reasons=[];
  if(cs.some(x=>duplicates.has(x.commitmentId)))reasons.push('duplicate-commitment-id');
  if(cs.some(x=>x.status==='unknown'))reasons.push('unknown-commitment-state');
  if(!n.owner)reasons.push('unassigned-shared-need');
  if(active.some(x=>!x.owner))reasons.push('unknown-commitment-owner');
  if(reasons.length)return {itemId,status:'hold',committedQuantity:null,reasons};
  const total=active.reduce((s,x)=>s+x.quantity,0),owners=distinct(active.map(x=>x.owner));
  if(owners.length>1)reasons.push('multiple-commitment-owners');
  if(active.some(x=>x.owner!==n.owner))reasons.push('commitment-owner-mismatch');
  if(total>n.required)reasons.push('overcommitted-quantity');
  if(total<n.required)reasons.push('uncovered-quantity');
  return {itemId,status:reasons.length?'review':'matched-commitment',committedQuantity:total,reasons};
 });
 const unresolved=commitments.filter(x=>!byNeed.has(x.itemId)).map(x=>x.commitmentId);
 const count=s=>rows.filter(x=>x.status===s).length;
 return {rows,unmatchedCommitmentIds:unresolved,totals:{matched:count('matched-commitment'),review:count('review'),hold:count('hold'),personalExcluded:count('personal-excluded')},notice:'Review recorded commitments only; planned commitments are not purchased and this tool buys nothing.'}
}
