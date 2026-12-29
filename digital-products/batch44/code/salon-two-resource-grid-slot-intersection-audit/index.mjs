import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,one,minutes,int,claimRecord} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'minute');const ids=new Set,ev=new Set,input=pair(x.resources,'resources');distinctAlias(input,'resource');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const role=one(r.role,['STAFF','STATION'],'role'),start=minutes(r.start,'start'),end=int(r.end,start+1,100000,'end');return {resource:r.resource,role,start,end}});if(new Set(rows.map(r=>r.role)).size!==2)throw Error('duplicate resource role');
 const D=int(x.D,1,100000,'duration'),g=int(x.g,1,100000,'grid step'),o=minutes(x.o,'grid origin'),start=Math.max(...rows.map(r=>r.start)),end=Math.min(...rows.map(r=>r.end)),kMin=Math.max(0,Math.ceil((start-o)/g)),kMax=Math.floor((end-D-o)/g),count=Math.max(0,kMax-kMin+1),earliest=count?o+kMin*g:null,latest=count?o+kMax*g:null;
 const starts=Array.from({length:count},(_,i)=>earliest+i*g),actual={start,end,count,earliest,latest},c=claimRecord(x.claims,x,ids,ev),claims={start:minutes(c.start,'claimed start'),end:minutes(c.end,'claimed end'),count:int(c.count,0,100001,'claimed count'),earliest:c.earliest===null?null:minutes(c.earliest,'claimed earliest'),latest:c.latest===null?null:minutes(c.latest,'claimed latest')},mismatches=Object.keys(actual).filter(k=>actual[k]!==claims[k]);
 return {status:mismatches.length?'held':'complete',actual,starts,claims,mismatches}
})}
