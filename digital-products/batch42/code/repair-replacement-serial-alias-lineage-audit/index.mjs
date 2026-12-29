import {hold,expectUnit,matchUnit,exactArray,pair,receipt,alias} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'record');const aliases=exactArray(x.aliases,3,'aliases').map(v=>alias(v,'fictional alias'));if(new Set(aliases).size!==3)throw Error('duplicate lineage alias');const ids=new Set,ev=new Set,input=pair(x.links,'links');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const from=alias(r.from,'predecessor'),to=alias(r.to,'successor');if(!aliases.includes(from)||!aliases.includes(to)||from===to)throw Error('unknown or self link');return {from,to}});
 const keys=rows.map(r=>JSON.stringify([r.from,r.to]));if(new Set(keys).size!==2)throw Error('duplicate link');const chain=aliases.slice(0,2).map((v,i)=>({from:v,to:aliases[i+1]})),chainMatches=chain.every(r=>keys.includes(JSON.stringify([r.from,r.to]))),terminal=chainMatches?aliases[2]:null,claimedTerminal=alias(x.claimedTerminal,'claimed terminal'),terminalMatches=terminal===claimedTerminal;
 return {status:chainMatches&&terminalMatches?'complete':'held',rows,chain,chainMatches,terminal,claimedTerminal,terminalMatches}
})}
