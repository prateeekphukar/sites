import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,dim,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const W=dim(x.W,'W'),H=dim(x.H,'H'),ids=new Set,ev=new Set,input=pair(x.rectangles,'rectangles');distinctAlias(input,'rect');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const x0=int(r.x0,0,W-1,'x0'),y0=int(r.y0,0,H-1,'y0'),x1=int(r.x1,x0+1,W,'x1'),y1=int(r.y1,y0+1,H,'y1');return {rect:r.rect,x0,y0,x1,y1,area:(x1-x0)*(y1-y0)}});
 const [a,b]=rows,iw=Math.max(0,Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0)),ih=Math.max(0,Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0)),overlap=iw*ih,union=a.area+b.area-overlap,uncovered=W*H-union,actual={iw,ih,overlap,union,uncovered},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,100000000,'claimed '+k);const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches?'complete':'held',rows,actual,claims,matches}
})}
