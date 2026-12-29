import {object,row,arr,id,amount,nullableInt,optText,groups,duplicateSet,rounded,significant} from '../common.mjs';
export function run(input){
 object(input);
 const targets=arr(input.targets,'targets').map(x=>{row(x);return {targetId:id(x.targetId),revision:id(x.revision),unit:id(x.unit),stitchSpan:amount(x.stitchSpan,'stitch reference span'),rowSpan:amount(x.rowSpan,'row reference span'),stitchTarget:amount(x.stitchTarget,'target stitches'),rowTarget:amount(x.rowTarget,'target rows'),reference:optText(x.reference,'target reference')}});
 const swatches=arr(input.swatches,'swatches').map(x=>{row(x);return {swatchId:id(x.swatchId),targetId:id(x.targetId),revision:id(x.revision),stitchUnit:id(x.stitchUnit),rowUnit:id(x.rowUnit),stitchSpan:amount(x.stitchSpan,'measured stitch span'),rowSpan:amount(x.rowSpan,'measured row span'),stitchCount:nullableInt(x.stitchCount,0,1000000,'stitches'),rowCount:nullableInt(x.rowCount,0,1000000,'rows'),reference:optText(x.reference,'measurement reference')}});
 const tm=groups(targets,x=>x.targetId),sm=groups(swatches,x=>x.swatchId),refs=duplicateSet(swatches.filter(x=>x.reference),x=>x.reference);
 const rows=[...sm].map(([swatchId,ss])=>{
  const s=ss[0],ts=tm.get(s.targetId)||[],t=ts[0],r=[];
  if(ss.length!==1)r.push('duplicate-swatch-id');
  if(ts.length!==1)r.push('missing-or-ambiguous-target');
  if(t&&(!t.reference||t.stitchSpan===null||t.stitchSpan<=0||t.rowSpan===null||t.rowSpan<=0||t.stitchTarget===null||t.rowTarget===null))r.push('target-not-evidenced');
  if(t&&(t.revision!==s.revision||t.unit!==s.stitchUnit||t.unit!==s.rowUnit))r.push('revision-or-unit-mismatch');
  if(!s.reference||s.stitchSpan===null||s.stitchSpan<=0||s.rowSpan===null||s.rowSpan<=0||s.stitchCount===null||s.rowCount===null)r.push('measurement-not-evidenced');
  if(s.reference&&refs.has(s.reference))r.push('duplicate-measurement-reference');
  let st=null,ro=null;
  if(!r.length){st=s.stitchCount/s.stitchSpan*t.stitchSpan;ro=s.rowCount/s.rowSpan*t.rowSpan;if(!Number.isFinite(st)||!Number.isFinite(ro)||st>1e12||ro>1e12)r.push('normalization-outside-supported-range')}
  const valid=!r.length;
  return {swatchId,targetId:s.targetId,revision:s.revision,status:valid?'comparison-calculated':'hold',unit:t?.unit??null,stitchReferenceSpan:valid?t.stitchSpan:null,rowReferenceSpan:valid?t.rowSpan:null,normalizedStitches:valid?significant(st):null,normalizedRows:valid?significant(ro):null,stitchDeviation:valid?rounded(st-t.stitchTarget):null,rowDeviation:valid?rounded(ro-t.rowTarget):null,reasons:r};
 });
 return {rows,unsampledTargetIds:[...tm.keys()].filter(id=>!swatches.some(x=>x.targetId===id)),notice:'Arithmetic normalization of supplied swatch counts only. No fit, needle, yarn, pattern or craft instruction.'};
}
