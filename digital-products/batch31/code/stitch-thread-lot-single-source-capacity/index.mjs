import {hold,pair,receipt,alias,one,nonneg,positive} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const color=alias(x.color,'color'),unit=one(x.unit,['mm'],'unit'),sameLot=one(x.sameLot,['YES','NO'],'same lot'),need=positive(x.need,'need'),ids=new Set,evidence=new Set,seen=new Set;
 const rows=pair(x.lots,'lots').map(r=>{receipt(r,x,ids,evidence);const lot=alias(r.lot,'lot');if(seen.has(lot))throw Error('duplicate lot alias');seen.add(lot);if(r.color!==color||r.unit!==unit)throw Error('lot color or unit mismatch');const mm=nonneg(r.mm,'unreserved mm');return {lot,mm,individualEligible:mm>=need,individualDeficit:Math.max(0,need-mm)}});
 const pooled=rows.reduce((n,r)=>n+r.mm,0),maxLot=Math.max(...rows.map(r=>r.mm)),individualCandidates=rows.filter(r=>r.individualEligible).map(r=>r.lot),eligible=sameLot==='YES'?maxLot>=need:pooled>=need;
 return {status:eligible?'complete':'held',rows,sameLot,need,pooled,maxLot,individualCandidates,pooledEligible:pooled>=need,eligible}
})}
