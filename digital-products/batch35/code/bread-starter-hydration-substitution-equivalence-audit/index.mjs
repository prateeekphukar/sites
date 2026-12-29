import {hold,expectUnit,positive,nonneg,bp,exactDiv,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'g');const oldMass=positive(x.oldMass,'old mass'),h1=bp(x.h1,'old hydration'),h2=bp(x.h2,'new hydration'),oldFresh=nonneg(x.oldFresh,'old fresh water'),claimedMass=int(x.claimedMass,1,11000000,'claimed mass'),claimedFresh=int(x.claimedFresh,0,11000000,'claimed fresh');
 const flour=exactDiv(oldMass*10000,10000+h1,'old flour'),oldWater=oldMass-flour,newWater=exactDiv(flour*h2,10000,'new water'),newMass=flour+newWater,newFresh=oldFresh+oldWater-newWater;
 const massMatches=claimedMass===newMass,freshMatches=claimedFresh===newFresh,nonnegative=newFresh>=0;
 return {status:massMatches&&freshMatches&&nonnegative?'complete':'held',oldMass,h1,h2,flour,oldWater,newWater,newMass,oldFresh,newFresh,claimedMass,claimedFresh,massMatches,freshMatches,nonnegative}
})}
