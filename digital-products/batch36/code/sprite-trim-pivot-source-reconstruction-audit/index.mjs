import {hold,expectUnit,pixels,dimension,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'px');const sw=dimension(x.sourceW,'source W'),sh=dimension(x.sourceH,'source H'),cw=dimension(x.cropW,'crop W'),ch=dimension(x.cropH,'crop H'),ox=pixels(x.offsetX,'offset X'),oy=pixels(x.offsetY,'offset Y');if(ox+cw>sw||oy+ch>sh)throw Error('crop outside source');
 const sx=int(x.sourceX,0,sw-1,'source X'),sy=int(x.sourceY,0,sh-1,'source Y'),lx=int(x.localX,-100000,100000,'local X'),ly=int(x.localY,-100000,100000,'local Y'),reconstructedX=lx+ox,reconstructedY=ly+oy,expectedLocalX=sx-ox,expectedLocalY=sy-oy,sourceBounds=reconstructedX>=0&&reconstructedX<sw&&reconstructedY>=0&&reconstructedY<sh,insideCrop=lx>=0&&lx<cw&&ly>=0&&ly<ch,matches=reconstructedX===sx&&reconstructedY===sy;
 return {status:sourceBounds&&matches?'complete':'held',reconstructedX,reconstructedY,expectedLocalX,expectedLocalY,sourceBounds,insideCrop,matches}
})}
