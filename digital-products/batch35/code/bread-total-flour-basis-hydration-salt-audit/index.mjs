import {hold,expectUnit,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'g');const f=nonneg(x.flour,'added flour'),w=nonneg(x.water,'added water'),sf=nonneg(x.starterFlour,'starter flour'),sw=nonneg(x.starterWater,'starter water'),salt=nonneg(x.salt,'salt'),fullFlour=f+sf,fullWater=w+sw;if(fullFlour===0)throw Error('zero full flour denominator');
 const hydration=Math.floor(10000*fullWater/fullFlour),saltRate=Math.floor(10000*salt/fullFlour),addedHydration=f?Math.floor(10000*w/f):null,addedSalt=f?Math.floor(10000*salt/f):null;
 const claimedFlour=int(x.claimedFlour,0,2000000,'claimed flour'),claimedWater=int(x.claimedWater,0,2000000,'claimed water'),claimedHydration=int(x.claimedHydration,0,20000000000,'claimed hydration'),claimedSalt=int(x.claimedSalt,0,10000000000,'claimed salt'),matches=fullFlour===claimedFlour&&fullWater===claimedWater&&hydration===claimedHydration&&saltRate===claimedSalt;
 return {status:matches?'complete':'held',fullFlour,fullWater,hydration,saltRate,addedHydration,addedSalt,claimedFlour,claimedWater,claimedHydration,claimedSalt,matches}
})}
