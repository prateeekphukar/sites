import {object,row,arr,id,bool,optText,groups,duplicateSet,pct} from '../common.mjs';
export function run(input){
 object(input);
 const sourceVersion=id(input.sourceVersion),targetVersion=id(input.targetVersion);
 const source=arr(input.source,'source').map(x=>{row(x);return {cueId:id(x.cueId),version:id(x.version),required:bool(x.required,'required source'),reference:optText(x.reference,'source inventory reference')}});
 const target=arr(input.target,'target').map(x=>{row(x);return {cueId:id(x.cueId),version:id(x.version),reference:optText(x.reference,'target inventory reference')}});
 const mappings=arr(input.mappings,'mappings').map(x=>{row(x);return {mappingId:id(x.mappingId),sourceCueId:id(x.sourceCueId),targetCueId:id(x.targetCueId),sourceVersion:id(x.sourceVersion),targetVersion:id(x.targetVersion),reference:optText(x.reference,'human mapping evidence')}});
 const sm=groups(source,x=>x.cueId),tm=groups(target,x=>x.cueId),ms=groups(mappings,x=>x.sourceCueId),mt=groups(mappings,x=>x.targetCueId),dup=duplicateSet(mappings,x=>x.mappingId),refs=duplicateSet(mappings.filter(x=>x.reference),x=>x.reference);
 const rows=[...sm].map(([cueId,ss])=>{
  const s=ss[0],mps=ms.get(cueId)||[],m=mps[0],r=[];
  if(ss.length!==1||s.version!==sourceVersion||!s.reference)r.push('source-not-uniquely-evidenced-at-version');
  if(mps.length!==1)r.push(mps.length?'source-split-or-duplicate-mapping':'missing-mapping');
  if(mps.some(x=>dup.has(x.mappingId)))r.push('duplicate-mapping-id');
  if(mps.some(x=>x.reference&&refs.has(x.reference)))r.push('duplicate-mapping-evidence');
  if(mps.some(x=>(mt.get(x.targetCueId)||[]).length!==1))r.push('target-merge-or-duplicate-mapping');
  if(m){const ts=tm.get(m.targetCueId)||[],t=ts[0];
   if(m.sourceVersion!==sourceVersion||m.targetVersion!==targetVersion)r.push('mapping-version-mismatch');
   if(!m.reference)r.push('mapping-not-evidenced');
   if(ts.length!==1||t.version!==targetVersion||!t.reference)r.push('target-not-uniquely-evidenced-at-version')}
  return {sourceCueId:cueId,required:ss.length===1?s.required:null,status:r.length?'hold':'mapping-recorded',targetCueId:r.length?null:m.targetCueId,reasons:r};
 });
 const covered=new Set(rows.filter(x=>x.status==='mapping-recorded').map(x=>x.targetCueId));
 const req=rows.filter(x=>x.required!==false),n=req.filter(x=>x.status==='mapping-recorded').length;
 const targetReview=[...tm].map(([cueId,ts])=>({targetCueId:cueId,status:ts.length!==1||ts[0].version!==targetVersion||!ts[0].reference?'held-target-inventory':covered.has(cueId)?'mapped-recorded':(mt.get(cueId)||[]).length?'held-mapping':'orphan-target'}));
 return {sourceVersion,targetVersion,rows,targetReview,requiredSourceCount:req.length,recordedRequiredMappings:n,coveragePercent:pct(n,req.length),unmatchedMappingIds:mappings.filter(x=>!sm.has(x.sourceCueId)||!tm.has(x.targetCueId)).map(x=>x.mappingId),notice:'Human-supplied cue ID mapping metadata only; strict one-to-one scope, no translation, content assessment or subtitle synchronization.'};
}
