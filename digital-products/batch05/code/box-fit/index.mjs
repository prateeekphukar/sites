import {object,int} from '../common.mjs';
const axes=['length','width','height'];
function dims(x,key){object(x,key);return axes.map(a=>int(x[a],1,100000,key+'.'+a));}
function asDims(a){return Object.fromEntries(axes.map((k,i)=>[k,a[i]]));}
const permutations=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const volume=(d)=>d.reduce((a,x)=>a*x,1);
export function run(input){
  const {boxInteriorMm,itemExteriorMm,wallClearanceMm=0,itemGapMm=0,allowRotation=true}=object(input);
  const box=dims(boxInteriorMm,'boxInteriorMm'), item=dims(itemExteriorMm,'itemExteriorMm');
  int(wallClearanceMm,0,50000,'wallClearanceMm');
  int(itemGapMm,0,100000,'itemGapMm');
  if(typeof allowRotation!=='boolean') throw new Error('allowRotation must be boolean');
  const usable=box.map(x=>x-2*wallClearanceMm);
  if(usable.some(x=>x<=0))throw new Error('wall clearance leaves no usable interior on at least one axis');
  const seen=new Set(), orientations=[];
  for(const perm of allowRotation?permutations:[permutations[0]]){
    const orientation=perm.map(i=>item[i]), key=orientation.join(',');
    if(seen.has(key))continue;
    seen.add(key);
    const perAxis=orientation.map((x,i)=>Math.floor((usable[i]+itemGapMm)/(x+itemGapMm)));
    const count=volume(perAxis),itemVolume=volume(item);
    orientations.push({itemOrientationMm:asDims(orientation),itemsAlongAxes:asDims(perAxis),estimatedCount:count,itemVolumeOccupiedMm3:itemVolume*count,usableVolumeShare:itemVolume*count/volume(usable)});
  }
  // Stable deterministic tie: first permutation in the table above.
  const best=orientations.reduce((a,b)=>a.estimatedCount>=b.estimatedCount?a:b);
  return {mode:'uniform-axis-grid-estimate',usableInteriorMm:asDims(usable),usableVolumeMm3:volume(usable),singleItemVolumeMm3:volume(item),best,orientations,limitations:'Rectangular rigid items, one common orientation, no compression, stacking-strength, payload, packaging or safety guarantee. Mixed-orientation packing not optimized.'};
}
