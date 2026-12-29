import {hold,exactArray,receipt,distinctAlias,expectUnit,matchUnit,positive,nonneg} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const ids=new Set,ev=new Set,input=exactArray(x.components,3,'components');distinctAlias(input,'component');const target=nonneg(x.target,'target'),claimedCapacity=nonneg(x.claimedCapacity,'claimed capacity');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const stock=nonneg(r.stock,'stock'),requirement=positive(r.requirement,'requirement'),claimedLeftover=nonneg(r.claimedLeftover,'claimed leftover');return {component:r.component,stock,requirement,floor:Math.floor(stock/requirement),claimedLeftover}});
 const capacity=Math.min(...rows.map(r=>r.floor));for(const r of rows){r.leftover=r.stock-capacity*r.requirement;r.matches=r.leftover===r.claimedLeftover}
 const capacityMatches=capacity===claimedCapacity,shortfall=Math.max(0,target-capacity);
 return {status:capacityMatches&&rows.every(r=>r.matches)&&shortfall===0?'complete':'held',rows,capacity,claimedCapacity,capacityMatches,target,shortfall}
})}
