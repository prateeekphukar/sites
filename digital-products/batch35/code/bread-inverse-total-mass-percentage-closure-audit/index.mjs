import {hold,expectUnit,positive,bp,exactDiv,nonneg} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'g');const mass=positive(x.mass,'total mass'),h=bp(x.h,'H bps'),s=bp(x.s,'S bps'),extra=bp(x.extra,'X bps'),denominator=10000+h+s+extra,flour=exactDiv(10000*mass,denominator,'flour'),water=exactDiv(flour*h,10000,'water'),salt=exactDiv(flour*s,10000,'salt'),xAmount=exactDiv(flour*extra,10000,'extra'),sum=flour+water+salt+xAmount;
 const claimedFlour=nonneg(x.claimedFlour,'claimed flour'),claimedWater=nonneg(x.claimedWater,'claimed water'),claimedSalt=nonneg(x.claimedSalt,'claimed salt'),claimedExtra=nonneg(x.claimedExtra,'claimed extra'),claimedSum=claimedFlour+claimedWater+claimedSalt+claimedExtra,matches=flour===claimedFlour&&water===claimedWater&&salt===claimedSalt&&xAmount===claimedExtra;
 return {status:matches&&sum===mass?'complete':'held',mass,denominator,flour,water,salt,extra:xAmount,sum,claimedFlour,claimedWater,claimedSalt,claimedExtra,claimedSum,matches}
})}
