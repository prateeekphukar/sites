import {hold,unit,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 unit(x);const refund=nonneg(x.refund,'refund cash'),freight=nonneg(x.freight,'freight'),processing=nonneg(x.processing,'processing'),credit=nonneg(x.credit,'received cash fee credit'),noncash=nonneg(x.noncash,'noncash recovery'),claimedCash=int(x.claimedCash,-1000000,3000000,'claimed cash'),claimedAdjusted=int(x.claimedAdjusted,-2000000,3000000,'claimed adjusted');
 const cash=refund+freight+processing-credit,adjusted=cash-noncash,cashMatches=cash===claimedCash,adjustedMatches=adjusted===claimedAdjusted;
 return {status:cashMatches&&adjustedMatches?'complete':'held',refund,freight,processing,credit,noncash,cash,adjusted,claimedCash,claimedAdjusted,cashMatches,adjustedMatches}
})}
