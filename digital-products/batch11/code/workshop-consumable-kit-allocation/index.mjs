import {object,row,arr,id,nullableInt,optText,groups,duplicateSet,tuple,pct} from '../common.mjs';
export function run(input){
 object(input);
 const demands=arr(input.demands,'demands').map(x=>{row(x);return {groupId:id(x.groupId),version:id(x.version),kits:nullableInt(x.kits,0,100000,'kit count')}});
 const bom=arr(input.requirements,'requirements').map(x=>{row(x);return {version:id(x.version),componentId:id(x.componentId),unit:id(x.unit),perKit:nullableInt(x.perKit,0,100000,'per kit'),evidence:optText(x.evidence,'version evidence')}});
 const stock=arr(input.stock,'stock').map(x=>{row(x);return {componentId:id(x.componentId),unit:id(x.unit),available:nullableInt(x.available,0,10000000000,'available'),evidence:optText(x.evidence,'stock evidence')}});
 const allocations=arr(input.allocations,'allocations').map(x=>{row(x);return {allocationId:id(x.allocationId),groupId:id(x.groupId),version:id(x.version),componentId:id(x.componentId),unit:id(x.unit),quantity:nullableInt(x.quantity,0,10000000000,'allocated quantity'),evidence:optText(x.evidence,'allocation evidence')}});
 const dm=groups(demands,x=>x.groupId),bm=groups(bom,x=>tuple(x.version,x.componentId)),sm=groups(stock,x=>x.componentId),am=groups(allocations,x=>tuple(x.groupId,x.componentId)),pool=groups(allocations,x=>x.componentId),dup=duplicateSet(allocations,x=>x.allocationId),refs=duplicateSet(allocations.filter(x=>x.evidence),x=>x.evidence);
 const poolReviews=new Map;
 for(const c of new Set([...sm.keys(),...pool.keys(),...bom.map(x=>x.componentId)])){
  const ss=sm.get(c)||[],s=ss[0],als=pool.get(c)||[],reasons=[];
  if(ss.length!==1||s.available===null||!s.evidence)reasons.push('stock-not-uniquely-evidenced');
  if(als.some(a=>dup.has(a.allocationId)))reasons.push('duplicate-allocation-id');
  if(als.some(a=>a.evidence&&refs.has(a.evidence)))reasons.push('duplicate-allocation-evidence');
  if(als.some(a=>a.quantity===null||!a.evidence))reasons.push('allocation-not-evidenced');
  if(als.some(a=>!s||a.unit!==s.unit))reasons.push('stock-unit-mismatch');
  if(als.some(a=>{let gs=dm.get(a.groupId)||[],b=bm.get(tuple(a.version,c))||[];return gs.length!==1||gs[0].version!==a.version||b.length!==1||b[0].unit!==a.unit||b[0].perKit===null||!b[0].evidence||gs[0].kits===null}))reasons.push('allocation-group-version-or-component-invalid');
  const known=als.every(a=>a.quantity!==null)?als.reduce((n,a)=>n+a.quantity,0):null;
  if(known!==null&&s&&s.available!==null&&known>s.available)reasons.push('stock-overallocated');
  poolReviews.set(c,{componentId:c,unit:ss.length===1?s.unit:null,available:ss.length===1?s.available:null,allocated:reasons.length?null:known,status:reasons.length?'hold':'stock-allocation-recorded',reasons});
 }
 const groupsOut=[...dm].map(([groupId,ds])=>{
  const d=ds[0],reasons=[],boms=[...bm.values()].filter(xs=>xs[0].version===d.version),parts=[];
  if(ds.length!==1)reasons.push('duplicate-demand-group');
  if(d.kits===null)reasons.push('kit-count-unknown');
  if(!boms.length)reasons.push('missing-versioned-requirements');
  for(const bs of boms){
   const b=bs[0],as=am.get(tuple(groupId,b.componentId))||[],rr=[];
   if(bs.length!==1||b.perKit===null||!b.evidence)rr.push('requirement-not-uniquely-evidenced');
   const p=poolReviews.get(b.componentId);
   if(p.status==='hold'||p.unit!==b.unit)rr.push('stock-pool-held');
   if(as.some(a=>a.version!==d.version||a.unit!==b.unit))rr.push('allocation-version-or-unit-mismatch');
   const need=ds.length!==1||d.kits===null||bs.length!==1||b.perKit===null?null:d.kits*b.perKit;
   const allocated=rr.length||need===null?null:as.reduce((n,a)=>n+a.quantity,0);
   if(allocated!==null&&allocated!==need)rr.push(allocated<need?'allocation-short':'allocation-excess');
   parts.push({componentId:b.componentId,unit:b.unit,required:need,allocated,status:rr.length||need===null?'hold':'allocation-matched',reasons:rr});
  }
  if(allocations.some(a=>a.groupId===groupId&&!bm.has(tuple(d.version,a.componentId))))reasons.push('unexpected-allocation-component');
  if(parts.some(x=>x.status==='hold'))reasons.push('component-allocation-held');
  return {groupId,version:d.version,kits:ds.length===1?d.kits:null,status:reasons.length?'hold':'planned-allocation-matched',parts,reasons};
 });
 const matched=groupsOut.filter(x=>x.status==='planned-allocation-matched').length;
 return {groups:groupsOut,pools:[...poolReviews.values()],groupCount:groupsOut.length,matchedGroups:matched,matchedPercent:pct(matched,groupsOut.length),unmatchedAllocationIds:allocations.filter(a=>!dm.has(a.groupId)).map(a=>a.allocationId),notice:'Planning of listed paper-craft consumable quantities only. No purchase, actual inventory mutation, safety or material-use guarantee.'};
}
