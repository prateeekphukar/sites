import {hold,pair,receipt,distinctAlias,unit,matchUnit,alias,nonneg,positive,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 unit(x);const ids=new Set,ev=new Set,input=pair(x.settled,'settled');distinctAlias(input,'settled');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);if(r.state!=='SETTLED')throw Error('original must be settled');return {settled:r.settled,amount:nonneg(r.amount,'amount'),sequence:int(r.sequence,1,1000000,'sequence'),claimedNet:nonneg(r.claimedNet,'claimed net')}});
 if(rows[0].sequence===rows[1].sequence)throw Error('duplicate sequence');
 const c=x.compensation;receipt(c,x,ids,ev);matchUnit(c,x);const compensation=alias(c.compensation,'compensation alias'),link=alias(c.link,'link'),amount=positive(c.amount,'compensation amount'),sequence=int(c.sequence,1,1000000,'sequence');
 if(rows.some(r=>r.settled===compensation))throw Error('compensation alias must be distinct');const target=rows.find(r=>r.settled===link);if(!target)throw Error('unknown compensation link');if(sequence<=Math.max(...rows.map(r=>r.sequence)))throw Error('compensation must follow both originals');if(amount>target.amount)throw Error('compensation exceeds linked original');
 for(const r of rows){r.compensated=r.settled===link?amount:0;r.net=r.amount-r.compensated;r.matches=r.net===r.claimedNet}
 const combined=rows.reduce((n,r)=>n+r.net,0),claimedCombined=int(x.claimedCombined,0,2000000,'claimed combined'),combinedMatches=combined===claimedCombined;
 return {status:rows.every(r=>r.matches)&&combinedMatches?'complete':'held',compensation:{compensation,link,amount,sequence},rows,combined,claimedCombined,combinedMatches}
})}
