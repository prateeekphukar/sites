import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,positive,int,alias} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'ms');const ids=new Set,ev=new Set,input=exactArray(x.frames,3,'frames');distinctAlias(input,'frame');
 const frames=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {frame:r.frame,duration:positive(r.duration,'duration ms')}});
 const expected=[frames[0].frame,frames[1].frame,frames[2].frame,frames[1].frame],duration=frames[0].duration+2*frames[1].duration+frames[2].duration,recorded=exactArray(x.recorded,4,'recorded aliases').map(v=>alias(v,'recorded alias')),claimedCount=int(x.claimedCount,0,100,'claimed count'),claimedDuration=int(x.claimedDuration,0,4000000,'claimed duration'),orderMatches=expected.every((v,i)=>v===recorded[i]),countMatches=claimedCount===4,durationMatches=claimedDuration===duration;
 return {status:orderMatches&&countMatches&&durationMatches?'complete':'held',frames,expected,count:4,duration,recorded,claimedCount,claimedDuration,orderMatches,countMatches,durationMatches}
})}
