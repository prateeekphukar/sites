import {object,row,arr,id,nullableInt,amount,optText,groups,duplicateSet,tuple,significant} from '../common.mjs';
// Compare decimal input values by integer cross-products, avoiding binary division threshold drift.
function fraction(value){const [mantissa,exponent='0']=String(value).toLowerCase().split('e');const [whole,tail='']=mantissa.split('.');const n=BigInt(whole+tail),scale=tail.length-Number(exponent);return scale>=0?[n,10n**BigInt(scale)]:[n*10n**BigInt(-scale),1n]}
function isBelow(pixels,unit,span,threshold){const [wn,wd]=fraction(span),[tn,td]=fraction(threshold);const [kn,kd]=unit==='mm'?[254n,10n]:[1n,1n];return BigInt(pixels)*kn*wd*td<wn*tn*kd}
export function run(input){
 object(input);
 const assets=arr(input.assets,'assets').map(x=>{row(x);return {assetId:id(x.assetId),version:id(x.version),pixelWidth:nullableInt(x.pixelWidth,0,1000000000,'effective pixel width'),pixelHeight:nullableInt(x.pixelHeight,0,1000000000,'effective pixel height'),reference:optText(x.reference,'effective pixel reference')}});
 const placements=arr(input.placements,'placements').map(x=>{row(x);return {placementId:id(x.placementId),assetId:id(x.assetId),version:id(x.version),width:amount(x.width,'placed width'),height:amount(x.height,'placed height'),unit:optText(x.unit,'placed physical unit'),minPpi:amount(x.minPpi,'minimum directional PPI'),reference:optText(x.reference,'placement reference')}});
 const am=groups(assets,x=>tuple(x.assetId,x.version)),pm=groups(placements,x=>x.placementId),refs=duplicateSet(placements.filter(x=>x.reference),x=>x.reference);
 const rows=[...pm].map(([placementId,ps])=>{
  const p=ps[0],as=am.get(tuple(p.assetId,p.version))||[],a=as[0],r=[];
  if(ps.length!==1)r.push('duplicate-placement-id');
  if(as.length!==1)r.push('asset-version-not-unique');
  if(a&&(!a.reference||!a.pixelWidth||!a.pixelHeight))r.push('pixel-dimensions-not-evidenced');
  if(!p.reference||!p.width||!p.height||!p.minPpi)r.push('placement-or-threshold-not-evidenced');
  if(!['in','mm'].includes(p.unit))r.push('unsupported-physical-unit');
  if(p.reference&&refs.has(p.reference))r.push('duplicate-placement-reference');
  let x=null,y=null;
  if(!r.length){const k=p.unit==='mm'?25.4:1;x=a.pixelWidth*k/p.width;y=a.pixelHeight*k/p.height;if(!Number.isFinite(x)||!Number.isFinite(y)||x>1e12||y>1e12)r.push('density-outside-supported-range')}
  const valid=!r.length;const belowX=valid&&isBelow(a.pixelWidth,p.unit,p.width,p.minPpi),belowY=valid&&isBelow(a.pixelHeight,p.unit,p.height,p.minPpi),below=belowX||belowY;
  return {placementId,assetId:p.assetId,version:p.version,status:valid?below?'below-user-threshold':'meets-user-threshold':'hold',horizontalPpi:valid?significant(x):null,verticalPpi:valid?significant(y):null,threshold:p.minPpi,belowDirections:valid?[...(belowX?['horizontal']:[]),...(belowY?['vertical']:[])]:null,reasons:r};
 });
 return {rows,unusedAssetVersions:assets.filter(a=>!placements.some(p=>p.assetId===a.assetId&&p.version===a.version)).map(a=>({assetId:a.assetId,version:a.version})),notice:'Calculates directional effective pixels per inch from supplied metadata and user threshold only; no image access, resizing, print quality or compliance claim.'};
}
