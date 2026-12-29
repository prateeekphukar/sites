import {object,row,arr,id,nullableInt,optText,groups,duplicateSet,tuple,pct,one} from '../common.mjs';
export function run(input){
 object(input);
 const bom=arr(input.bom,'bom').map(x=>{row(x);return {version:id(x.version),componentId:id(x.componentId),unit:id(x.unit),quantity:nullableInt(x.quantity,0,100000,'required quantity'),evidence:optText(x.evidence,'BOM evidence')}});
 const kits=arr(input.kits,'kits').map(x=>{row(x);return {kitId:id(x.kitId),version:id(x.version)}});
 const observations=arr(input.observations,'observations').map(x=>{row(x);return {recordId:id(x.recordId),kitId:id(x.kitId),version:id(x.version),componentId:id(x.componentId),unit:id(x.unit),quantity:nullableInt(x.quantity,0,100000,'observed quantity'),state:one(x.state,['counted','unknown'],'state'),evidence:optText(x.evidence,'observation evidence')}});
 const bg=groups(bom,x=>tuple(x.version,x.componentId)),kg=groups(kits,x=>x.kitId),og=groups(observations,x=>tuple(x.kitId,x.componentId)),dup=duplicateSet(observations,x=>x.recordId),refs=duplicateSet(observations.filter(x=>x.evidence),x=>x.evidence);
 const rows=[...kg].map(([kitId,ks])=>{
  const k=ks[0],defs=[...bg.values()].filter(xs=>xs[0].version===k.version),reasons=[],parts=[];
  if(ks.length!==1)reasons.push('duplicate-kit');
  if(!defs.length)reasons.push('missing-versioned-bom');
  for(const bs of defs){
   const b=bs[0],os=og.get(tuple(kitId,b.componentId))||[],o=os[0],rr=[];
   if(bs.length!==1||b.quantity===null||!b.evidence)rr.push('BOM-not-uniquely-evidenced');
   if(os.length!==1)rr.push(os.length?'ambiguous-component-count':'missing-component-count');
   if(os.some(x=>dup.has(x.recordId)))rr.push('duplicate-record');
   if(os.some(x=>x.evidence&&refs.has(x.evidence)))rr.push('duplicate-evidence');
   if(o){if(o.version!==k.version||o.unit!==b.unit)rr.push('component-version-or-unit-mismatch');
    if(o.quantity===null||o.state!=='counted'||!o.evidence)rr.push('component-not-evidenced');}
   const observed=rr.length?null:o.quantity;
   if(observed!==null&&observed!==b.quantity)rr.push(observed<b.quantity?'quantity-short':'quantity-excess');
   parts.push({componentId:b.componentId,unit:b.unit,expected:bs.length===1?b.quantity:null,observed,status:rr.length?'hold':'count-matched',reasons:rr});
  }
  const unexpected=observations.filter(x=>x.kitId===kitId&&!bg.has(tuple(k.version,x.componentId))).map(x=>x.recordId);
  if(unexpected.length)reasons.push('unexpected-component');
  if(parts.some(x=>x.status==='hold'))reasons.push('component-count-held');
  return {kitId,version:k.version,status:reasons.length?'hold':'known-BOM-count-matched',parts,unexpectedRecordIds:unexpected,reasons};
 });
 const matched=rows.filter(x=>x.status==='known-BOM-count-matched').length;
 return {rows,kitCount:rows.length,matchedKits:matched,matchedPercent:pct(matched,rows.length),unmatchedObservationIds:observations.filter(x=>!kg.has(x.kitId)).map(x=>x.recordId),notice:'Observed count against the supplied paper-craft BOM revision only, not safety, usability, condition or completeness of unknown requirements.'};
}
