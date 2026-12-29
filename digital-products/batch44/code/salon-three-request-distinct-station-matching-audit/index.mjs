import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,alias,bool,claimRecord} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'record');const ids=new Set,ev=new Set,stations=exactArray(x.stations,3,'stations');distinctAlias(stations,'station');const stationAliases=stations.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return r.station});
 const input=exactArray(x.requests,3,'requests');distinctAlias(input,'request');const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {request:r.request,allowed:exactArray(r.allowed,3,'flags').map(v=>bool(v,'compatibility flag'))}});
 const permutations=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)if(new Set([i,j,k]).size===3)permutations.push([i,j,k]);
 const valid=permutations.filter(p=>p.every((v,i)=>rows[i].allowed[v])).map(p=>p.map(v=>stationAliases[v])).sort((a,b)=>JSON.stringify(a)<JSON.stringify(b)?-1:JSON.stringify(a)>JSON.stringify(b)?1:0);
 const cr=claimRecord(x.claim,x,ids,ev),claimed=exactArray(cr.assignment,3,'claimed assignment').map(v=>alias(v,'claimed station'));if(new Set(claimed).size!==3||!claimed.every(v=>stationAliases.includes(v)))throw Error('claimed stations must be distinct known aliases');
 const positions=exactArray(cr.positions,3,'observed positions');for(const [i,r] of positions.entries()){receipt(r,x,ids,ev);matchUnit(r,x);if(r.position!==i+1||r.request!==rows[i].request||r.station!==claimed[i])throw Error('observed position contradicts assignment')}const eligible=valid.some(p=>p.every((v,i)=>v===claimed[i])),lexFirst=valid[0]??null;
 return {status:eligible?'complete':'held',examined:permutations.length,validCount:valid.length,valid,lexFirst,claimed,eligible}
})}
