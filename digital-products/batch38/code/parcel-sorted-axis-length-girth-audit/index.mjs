import {hold,expectUnit,axes,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const sorted=axes(x.axes,'axes').sort((a,b)=>a-b),longest=sorted[2],girth=2*(sorted[0]+sorted[1]),total=longest+girth,claimedLongest=int(x.claimedLongest,1,10000,'claimed longest'),claimedGirth=int(x.claimedGirth,1,40000,'claimed girth'),claimedTotal=int(x.claimedTotal,1,50000,'claimed total'),matches=longest===claimedLongest&&girth===claimedGirth&&total===claimedTotal;
 return {status:matches?'complete':'held',sorted,longest,girth,total,claimedLongest,claimedGirth,claimedTotal,matches}
})}
