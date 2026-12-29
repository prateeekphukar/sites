import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,pixels,dimension,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'px');const width=dimension(x.width,'atlas W'),height=dimension(x.height,'atlas H'),ids=new Set,ev=new Set,input=pair(x.rectangles,'rectangles');distinctAlias(input,'rect');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const px=pixels(r.x,'x'),py=pixels(r.y,'y'),w=dimension(r.w,'w'),h=dimension(r.h,'h'),p=pixels(r.pad,'pad');if(typeof r.claimedBounds!=='boolean')throw Error('claimed bounds must be boolean');const x1=px-p,y1=py-p,x2=px+w+p,y2=py+h+p,bounds=x1>=0&&y1>=0&&x2<=width&&y2<=height;return {rect:r.rect,x1,y1,x2,y2,bounds,claimedBounds:r.claimedBounds,boundsMatch:bounds===r.claimedBounds}});
 const [a,b]=rows,overlapW=Math.max(0,Math.min(a.x2,b.x2)-Math.max(a.x1,b.x1)),overlapH=Math.max(0,Math.min(a.y2,b.y2)-Math.max(a.y1,b.y1)),area=overlapW*overlapH,claimedArea=int(x.claimedArea,0,90000000000,'claimed area'),areaMatches=claimedArea===area;
 return {status:rows.every(r=>r.bounds&&r.boundsMatch)&&area===0&&areaMatches?'complete':'held',rows,overlapW,overlapH,area,claimedArea,areaMatches}
})}
