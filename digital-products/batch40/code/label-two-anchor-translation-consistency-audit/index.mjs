import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,dim,int,bool} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const W=dim(x.W,'W'),H=dim(x.H,'H'),t=int(x.t,0,10000,'tolerance'),ids=new Set,ev=new Set,input=pair(x.anchors,'anchors');distinctAlias(input,'anchor');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const sx=int(r.sx,0,W,'source x'),sy=int(r.sy,0,H,'source y'),ox=int(r.ox,0,W,'observed x'),oy=int(r.oy,0,H,'observed y');return {anchor:r.anchor,sx,sy,ox,oy,dx:ox-sx,dy:oy-sy}});
 const [a,b]=rows;if(a.sx===b.sx&&a.sy===b.sy)throw Error('duplicate source point');if(a.ox===b.ox&&a.oy===b.oy)throw Error('duplicate observed point');
 const dxA=a.dx,dyA=a.dy,dxB=b.dx,dyB=b.dy,maxDifference=Math.max(Math.abs(dxA-dxB),Math.abs(dyA-dyB)),within=maxDifference<=t,actual={dxA,dyA,dxB,dyB,maxDifference,within},claims={};for(const k of ['dxA','dyA','dxB','dyB'])claims[k]=int(x.claims?.[k],-10000,10000,'claimed '+k);claims.maxDifference=int(x.claims?.maxDifference,0,20000,'claimed max difference');claims.within=bool(x.claims?.within,'claimed within');const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches&&within?'complete':'held',rows,t,actual,claims,matches}
})}
