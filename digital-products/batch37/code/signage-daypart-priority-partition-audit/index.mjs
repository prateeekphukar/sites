import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,positive,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'s');const horizon=positive(x.horizon,'horizon'),ids=new Set,ev=new Set,input=pair(x.overrides,'overrides');distinctAlias(input,'alias');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);if(!['B','C'].includes(r.alias))throw Error('override alias must be B or C');const start=int(r.start,0,horizon-1,'start'),end=int(r.end,start+1,horizon,'end'),priority=int(r.priority,0,1000000,'priority');return {alias:r.alias,start,end,priority,length:end-start}});
 const b=rows.find(r=>r.alias==='B'),c=rows.find(r=>r.alias==='C'),intersection=Math.max(0,Math.min(b.end,c.end)-Math.max(b.start,c.start)),base=horizon-(b.length+c.length-intersection),B=b.length-intersection+(b.priority>c.priority?intersection:0),C=c.length-intersection+(c.priority>b.priority?intersection:0),conflict=b.priority===c.priority?intersection:0,total=base+B+C+conflict;
 const actual={A:base,B,C,conflict,total},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,horizon,'claimed '+k);const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches&&conflict===0?'complete':'held',intersection,actual,claims,matches}
})}
