import {object,int,string,arr} from '../common.mjs';
export function run(input){
  const {demandUnits,currencyCode,tiers}=object(input);
  int(demandUnits,1,1000000,'demandUnits');if(typeof currencyCode!=='string'||!/^[A-Z]{3}$/.test(currencyCode))throw new Error('currencyCode must be three uppercase letters, used as a label only');
  const seen=new Set();
  const comparisons=arr(tiers,'tiers',1,100).map((raw,index)=>{
    const t=object(raw,'tier '+(index+1)),label=string(t.label,'label',120).trim(),key=label.normalize('NFC').toLowerCase();
    if(seen.has(key))throw new Error('duplicate tier label');seen.add(key);
    const min=int(t.minimumUnits,1,1000000,'minimumUnits'), multiple=int(t.packMultiple,1,1000000,'packMultiple');
    const per=int(t.unitPriceMinor,0,100000000,'unitPriceMinor');
    const freight=int(t.freightMinor,0,1000000000,'freightMinor');
    const duty=int(t.explicitDutyMinor,0,1000000000,'explicitDutyMinor');
    const other=int(t.otherFixedMinor,0,1000000000,'otherFixedMinor');
    const orderUnits=Math.ceil(Math.max(demandUnits,min)/multiple)*multiple;
    const goodsMinor=orderUnits*per,totalMinor=goodsMinor+freight+duty+other;
    return {label,orderUnits,surplusUnits:orderUnits-demandUnits,goodsMinor,freightMinor:freight,explicitDutyMinor:duty,otherFixedMinor:other,totalMinor,
      landedPerPurchasedUnit:{numeratorMinor:totalMinor,denominatorUnits:orderUnits},
      costPerDemandUnitIfSurplusHasZeroCredit:{numeratorMinor:totalMinor,denominatorUnits:demandUnits}};
  });
  const ranked=[...comparisons].sort((a,b)=>a.totalMinor-b.totalMinor);
  return {currencyCode,demandUnits,comparisons,lowestSubmittedTotalMinor:ranked[0].totalMinor,lowestTotalOptions:ranked.filter(x=>x.totalMinor===ranked[0].totalMinor).map(x=>x.label),note:'Amounts are exact integer minor units. Per-unit values are reported as fractions, not rounded. Only caller-provided fixed costs and tier assumptions are considered; no tax/duty/currency calculations or procurement action.'};
}
