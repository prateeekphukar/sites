import {hold,letters} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const source=letters(x.source,3,8,'source'),candidate=letters(x.candidate,3,8,'candidate'),hist=s=>Array.from({length:26},(_,i)=>[...s].filter(c=>c.charCodeAt(0)===65+i).length),a=hist(source),b=hist(candidate);
 const mismatches=a.flatMap((n,i)=>n===b[i]?[]:[{letter:String.fromCharCode(65+i),source:n,candidate:b[i],delta:b[i]-n}]),differentOrder=source!==candidate;
 return {status:mismatches.length===0&&differentOrder?'complete':'held',sourceLength:source.length,candidateLength:candidate.length,sourceCounts:a,candidateCounts:b,mismatches,differentOrder}
})}
