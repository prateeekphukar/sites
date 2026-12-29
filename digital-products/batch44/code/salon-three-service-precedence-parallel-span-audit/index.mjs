import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,alias,one,minutes,int,claimRecord} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'minute');const s=minutes(x.s,'start'),ids=new Set,ev=new Set,input=exactArray(x.services,3,'services');distinctAlias(input,'service');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {service:one(r.service,['A','B','C'],'service'),duration:int(r.duration,1,100000,'duration'),resource:alias(r.resource,'resource')}});
 const a=rows.find(r=>r.service==='A'),b=rows.find(r=>r.service==='B'),c=rows.find(r=>r.service==='C');if(a.resource!==b.resource||a.resource===c.resource)throw Error('resource relation invalid');if(x.precedence!=='A_BEFORE_B_C_INDEPENDENT')throw Error('invalid precedence');
 const Aend=s+a.duration,Bstart=Aend,Bend=Bstart+b.duration,Cend=s+c.duration,elapsed=Math.max(Bend,Cend)-s,sum=a.duration+b.duration+c.duration,overlap=sum-elapsed,actual={Aend,Bstart,Bend,Cend,elapsed,sum,overlap},claim=claimRecord(x.claims,x,ids,ev),claims={};for(const k of Object.keys(actual))claims[k]=int(claim[k],0,300000,'claimed '+k);const mismatches=Object.keys(actual).filter(k=>actual[k]!==claims[k]);
 return {status:mismatches.length?'held':'complete',actual,claims,mismatches}
})}
