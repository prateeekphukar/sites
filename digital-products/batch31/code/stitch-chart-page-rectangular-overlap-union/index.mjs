import {hold,pair,receipt,alias,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const w=int(x.width,1,1000,'chart width'),h=int(x.height,1,1000,'chart height'),chartArea=w*h,claimed=int(x.claimedUnion,0,chartArea,'claimed union'),ids=new Set,evidence=new Set,seen=new Set;
 const rows=pair(x.pages,'pages').map(r=>{receipt(r,x,ids,evidence);const page=alias(r.page,'page');if(seen.has(page))throw Error('duplicate page alias');seen.add(page);const x1=int(r.x1,1,w,'x1'),x2=int(r.x2,x1,w,'x2'),y1=int(r.y1,1,h,'y1'),y2=int(r.y2,y1,h,'y2');return {page,x1,x2,y1,y2,area:(x2-x1+1)*(y2-y1+1)}});
 const [a,b]=rows,overlapWidth=Math.max(0,Math.min(a.x2,b.x2)-Math.max(a.x1,b.x1)+1),overlapHeight=Math.max(0,Math.min(a.y2,b.y2)-Math.max(a.y1,b.y1)+1),overlap=overlapWidth*overlapHeight,union=a.area+b.area-overlap,uncovered=chartArea-union,claimMatches=claimed===union,fullCoverage=uncovered===0;
 return {status:claimMatches&&fullCoverage?'complete':'held',rows,chartArea,overlapWidth,overlapHeight,overlap,union,uncovered,claimed,claimMatches,fullCoverage}
})}
