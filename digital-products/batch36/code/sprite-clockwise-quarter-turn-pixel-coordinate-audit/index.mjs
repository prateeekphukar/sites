import {hold,expectUnit,pixels,dimension,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'px');const w=dimension(x.width,'width'),h=dimension(x.height,'height'),u=int(x.u,0,w-1,'u'),v=int(x.v,0,h-1,'v'),ox=pixels(x.originX,'origin X'),oy=pixels(x.originY,'origin Y'),rx=h-1-v,ry=u,ax=ox+rx,ay=oy+ry,claimedW=dimension(x.claimedW,'claimed W'),claimedH=dimension(x.claimedH,'claimed H'),claimedX=int(x.claimedX,0,200000,'claimed X'),claimedY=int(x.claimedY,0,200000,'claimed Y'),cu=claimedY-oy,cv=h-1-(claimedX-ox),inverseBounds=cu>=0&&cu<w&&cv>=0&&cv<h,dimMatches=claimedW===h&&claimedH===w,pointMatches=claimedX===ax&&claimedY===ay;
 return {status:dimMatches&&pointMatches&&inverseBounds?'complete':'held',rotatedW:h,rotatedH:w,rotatedX:rx,rotatedY:ry,absoluteX:ax,absoluteY:ay,inverseU:cu,inverseV:cv,inverseBounds,dimMatches,pointMatches}
})}
