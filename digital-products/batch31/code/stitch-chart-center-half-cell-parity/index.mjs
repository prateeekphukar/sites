import {hold,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const w=int(x.width,1,1000,'width'),h=int(x.height,1,1000,'height'),x2=int(x.x2,0,2*w,'x2'),y2=int(x.y2,0,2*h,'y2');
 const axis=(observed,expected)=>({observed,expected,observedKind:observed%2?'midpoint':'boundary',expectedKind:expected%2?'midpoint':'boundary',offset:observed-expected,matches:observed===expected}),xx=axis(x2,w),yy=axis(y2,h);
 return {status:xx.matches&&yy.matches?'complete':'held',x:xx,y:yy}
})}
