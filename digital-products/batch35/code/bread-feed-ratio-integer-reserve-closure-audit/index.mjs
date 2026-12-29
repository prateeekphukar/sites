import {hold,expectUnit,exactArray,positive,nonneg,int,exactDiv} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'g');const total=positive(x.total,'total'),ratio=exactArray(x.ratio,3,'ratio').map(v=>int(v,1,1000,'ratio part')),sum=ratio.reduce((n,v)=>n+v,0),components=ratio.map(v=>exactDiv(total*v,sum,'component')),claimedComponents=exactArray(x.claimedComponents,3,'claimed components').map(v=>nonneg(v,'claimed component')),use=nonneg(x.use,'use'),reserve=nonneg(x.reserve,'reserve'),leftover=total-use-reserve,claimedLeftover=nonneg(x.claimedLeftover,'claimed leftover'),componentsMatch=components.every((v,i)=>v===claimedComponents[i]),leftoverMatches=leftover===claimedLeftover,withinTotal=leftover>=0;
 return {status:componentsMatch&&leftoverMatches&&withinTotal?'complete':'held',total,ratio,components,claimedComponents,use,reserve,leftover,claimedLeftover,componentsMatch,leftoverMatches,withinTotal}
})}
