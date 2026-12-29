import {hold,expectUnit,matchUnit,exactArray,pair,receipt,distinctAlias,alias,int,bool} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const ids=new Set,ev=new Set,roles=pair(x.roles,'roles').map(v=>alias(v,'role'));if(new Set(roles).size!==2)throw Error('duplicate role alias');const input=exactArray(x.records,6,'records');distinctAlias(input,'record');
 const rows=input.map((r,i)=>{receipt(r,x,ids,ev);matchUnit(r,x);if(r.position!==i+1)throw Error('records must be ordered 1..6');if(!roles.includes(r.topic))throw Error('unknown topic');return {record:r.record,position:r.position,topic:r.topic}}),countA=rows.filter(r=>r.topic===roles[0]).length,countB=6-countA,bound=int(x.bound,1,6,'bound');
 let transitions=0,longest=1,run=1;for(let i=1;i<6;i++){if(rows[i].topic!==rows[i-1].topic){transitions++;run=1}else run++;longest=Math.max(longest,run)}
 const within=longest<=bound,actual={countA,countB,transitions,longest,within},claims={};for(const k of ['countA','countB','transitions','longest'])claims[k]=int(x.claims?.[k],0,6,'claimed '+k);claims.within=bool(x.claims?.within,'claimed within');const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches&&within?'complete':'held',rows,roles,bound,actual,claims,matches}
})}
