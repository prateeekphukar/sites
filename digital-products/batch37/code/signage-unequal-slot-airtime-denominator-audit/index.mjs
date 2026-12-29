import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,one,positive,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'s');const ids=new Set,ev=new Set,input=exactArray(x.slots,3,'slots');distinctAlias(input,'slot');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const role=one(r.role,['TARGET','HOUSE','FILLER'],'role'),duration=positive(r.duration,'duration'),count=nonneg(r.count,'count');return {slot:r.slot,role,duration,count,airtime:duration*count}});if(new Set(rows.map(r=>r.role)).size!==3)throw Error('duplicate role');
 const denominator=rows.reduce((n,r)=>n+r.airtime,0),target=rows.find(r=>r.role==='TARGET'),numerator=target.airtime,totalCount=rows.reduce((n,r)=>n+r.count,0),bps=denominator?Number(BigInt(numerator)*10000n/BigInt(denominator)):null,countBps=totalCount?Math.floor(target.count*10000/totalCount):null;
 const claimedFull=int(x.claimedFull,0,3000000000000,'claimed full'),claimedTarget=int(x.claimedTarget,0,1000000000000,'claimed target'),claimedBps=x.claimedBps===null?null:int(x.claimedBps,0,10000,'claimed bps'),matches=denominator===claimedFull&&numerator===claimedTarget&&bps===claimedBps;
 return {status:matches?'complete':'held',rows,denominator,numerator,totalCount,bps,countBps,claimedFull,claimedTarget,claimedBps,matches}
})}
