import {object,row,arr,id,nullableInt,optText,groups,duplicateSet,tuple,pct} from '../common.mjs';
export function run(input){
 object(input);
 const dims=x=>({format:id(x.format,'format'),width:nullableInt(x.width,0,1000000,'pixel width'),height:nullableInt(x.height,0,1000000,'pixel height')});
 const required=arr(input.required,'required').map(x=>{row(x);return {sourceAssetId:id(x.sourceAssetId),sourceVersion:id(x.sourceVersion),renditionId:id(x.renditionId),...dims(x),approvedRef:optText(x.approvedRef,'approved source reference')}});
 const observed=arr(input.observed,'observed').map(x=>{row(x);return {recordId:id(x.recordId),sourceAssetId:id(x.sourceAssetId),sourceVersion:id(x.sourceVersion),renditionId:id(x.renditionId),...dims(x),exportAssetId:optText(x.exportAssetId,'export alias'),reference:optText(x.reference,'metadata reference')}});
 const key=x=>tuple(x.sourceAssetId,x.renditionId),qm=groups(required,key),om=groups(observed,key),dup=duplicateSet(observed,x=>x.recordId),assets=duplicateSet(observed.filter(x=>x.exportAssetId),x=>x.exportAssetId),refs=duplicateSet(observed.filter(x=>x.reference),x=>x.reference);
 const rows=[...qm].map(([k,qs])=>{
  const q=qs[0],os=om.get(k)||[],o=os[0],r=[];
  if(qs.length!==1||!q.approvedRef||!q.width||!q.height)r.push('requirement-not-uniquely-evidenced');
  if(os.length!==1)r.push(os.length?'ambiguous-export-evidence':'missing-export-evidence');
  if(os.some(x=>dup.has(x.recordId)))r.push('duplicate-export-record');
  if(os.some(x=>x.exportAssetId&&assets.has(x.exportAssetId)))r.push('reused-export-asset');
  if(os.some(x=>x.reference&&refs.has(x.reference)))r.push('duplicate-export-reference');
  if(o){if(o.sourceVersion!==q.sourceVersion)r.push('stale-source-version');
   if(!o.exportAssetId||!o.reference||!o.width||!o.height)r.push('observed-metadata-not-evidenced');
   if(o.format!==q.format||o.width!==q.width||o.height!==q.height)r.push('format-or-pixel-dimension-mismatch')}
  return {sourceAssetId:q.sourceAssetId,sourceVersion:q.sourceVersion,renditionId:q.renditionId,status:r.length?'hold':'exact-export-recorded',exportAssetId:r.length?null:o.exportAssetId,reasons:r};
 });
 const matched=rows.filter(x=>x.status==='exact-export-recorded').length;
 const unexpectedExportIds=observed.filter(x=>!qm.has(key(x))).map(x=>x.recordId);
 const sourceReviews=[...groups(rows,x=>x.sourceAssetId)].map(([sourceAssetId,parts])=>({sourceAssetId,status:parts.some(x=>x.status==='hold')||observed.some(x=>x.sourceAssetId===sourceAssetId&&!qm.has(key(x)))?'hold':'known-renditions-matched'}));
 return {rows,sourceReviews,requiredRenditionCount:rows.length,matchedRenditions:matched,matchedPercent:pct(matched,rows.length),unexpectedExportIds,notice:'Supplied approved-source and export metadata only; no file read, conversion, color, visual quality or actual publication verification.'};
}
