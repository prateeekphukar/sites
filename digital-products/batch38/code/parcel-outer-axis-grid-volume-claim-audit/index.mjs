import {hold,expectUnit,axes,int,ceilDiv} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const rawAxes=axes(x.axes,'axes'),step=int(x.step,1,1000,'step'),gridAxes=rawAxes.map(n=>ceilDiv(n,step)*step),product=a=>a.reduce((n,v)=>n*v,1),raw=product(rawAxes),quantized=product(gridAxes),delta=quantized-raw,claimedRaw=int(x.claimedRaw,1,2000000000000,'claimed raw'),claimedQuantized=int(x.claimedQuantized,1,2000000000000,'claimed quantized'),claimedDelta=int(x.claimedDelta,0,2000000000000,'claimed delta'),matches=raw===claimedRaw&&quantized===claimedQuantized&&delta===claimedDelta;
 return {status:matches?'complete':'held',rawAxes,gridAxes,raw,quantized,delta,claimedRaw,claimedQuantized,claimedDelta,matches}
})}
