import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,positive,int,one} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'minute');const horizon=positive(x.horizon,'horizon'),ids=new Set,ev=new Set,input=pair(x.intervals,'intervals');distinctAlias(input,'interval');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const reason=one(r.reason,['APPROVAL','PARTS'],'reason'),start=int(r.start,0,horizon,'start'),end=int(r.end,start,horizon,'end');return {interval:r.interval,reason,start,end,length:end-start}});if(new Set(rows.map(r=>r.reason)).size!==2)throw Error('duplicate wait reason');
 const a=rows.find(r=>r.reason==='APPROVAL'),b=rows.find(r=>r.reason==='PARTS'),both=Math.max(0,Math.min(a.end,b.end)-Math.max(a.start,b.start)),approvalOnly=a.length-both,partsOnly=b.length-both,union=approvalOnly+partsOnly+both,neither=horizon-union,partition=approvalOnly+partsOnly+both+neither;
 return {status:partition===horizon?'complete':'held',rows,horizon,approvalOnly,partsOnly,both,neither,union,partition}
})}
