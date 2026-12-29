import {object,row,arr,id,bool,optText,one,groups,duplicateSet,tuple,pct} from '../common.mjs';
export function run(input){
 object(input);
 const keyFields=x=>({sku:id(x.sku),variant:id(x.variant),angle:id(x.angle),role:id(x.role),version:id(x.version)});
 const required=arr(input.required,'required').map(x=>{row(x);return {...keyFields(x),required:bool(x.required,'required'),reference:optText(x.reference,'requirement reference')}});
 const captures=arr(input.captures,'captures').map(x=>{row(x);return {...keyFields(x),recordId:id(x.recordId),assetId:optText(x.assetId,'asset alias'),state:one(x.state,['captured','unknown','missing'],'capture state'),reference:optText(x.reference,'capture evidence')}});
 const key=x=>tuple(x.sku,x.variant,x.angle,x.role,x.version),base=x=>tuple(x.sku,x.variant,x.angle,x.role),qm=groups(required,key),cm=groups(captures,key),bm=groups(captures,base),dup=duplicateSet(captures,x=>x.recordId),assets=duplicateSet(captures.filter(x=>x.assetId),x=>x.assetId),refs=duplicateSet(captures.filter(x=>x.reference),x=>x.reference);
 const rows=[...qm].map(([k,qs])=>{
  const q=qs[0],cs=cm.get(k)||[],c=cs[0],r=[];
  if(qs.length!==1||!q.reference)r.push('requirement-not-uniquely-evidenced');
  if(cs.length!==1)r.push(cs.length?'ambiguous-shot-evidence':'missing-shot-evidence');
  if((bm.get(base(q))||[]).some(x=>!qm.has(key(x))))r.push('unexpected-shot-version');
  if(cs.some(x=>dup.has(x.recordId)))r.push('duplicate-capture-id');
  if(cs.some(x=>x.assetId&&assets.has(x.assetId)))r.push('reused-asset');
  if(cs.some(x=>x.reference&&refs.has(x.reference)))r.push('reused-capture-evidence');
  if(c&&(c.state!=='captured'||!c.assetId||!c.reference))r.push('capture-not-evidenced');
  return {...keyFields(q),required:qs.length===1?q.required:null,status:r.length?'hold':'capture-recorded',assetId:r.length?null:c.assetId,reasons:r};
 });
 const req=rows.filter(x=>x.required!==false),n=req.filter(x=>x.status==='capture-recorded').length;
 const unexpectedCaptureIds=captures.filter(x=>!qm.has(key(x))).map(x=>x.recordId);
 return {rows,requiredShotCount:req.length,recordedRequiredShots:n,requiredCoveragePercent:pct(n,req.length),optionalShotCount:rows.filter(x=>x.required===false).length,unexpectedCaptureIds,notice:'Supplied capture metadata only; no image, visual quality, rights, approval or publication verification.'};
}
