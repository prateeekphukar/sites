import {hold,exactArray,receipt,distinctAlias,unit,matchUnit,int,alias} from '../common.mjs';
export function run(x){return hold(x,()=>{
 unit(x);const start=int(x.start,0,3650,'start'),end=int(x.end,start+1,3650,'end'),cutoff=int(x.cutoff,end,3650,'cutoff'),ids=new Set,ev=new Set,orders=exactArray(x.orders,3,'orders'),obs=exactArray(x.observations,3,'observations');distinctAlias(orders,'order');distinctAlias(obs,'observation');distinctAlias(obs,'link');
 const source=orders.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {order:r.order,saleDay:int(r.saleDay,0,3650,'sale day'),sold:int(r.sold,0,1000,'sold')}});
 const observations=obs.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const link=alias(r.link,'link'),o=source.find(v=>v.order===link);if(!o)throw Error('unknown observation link');return {link,day:int(r.day,o.saleDay,3650,'observation day'),qty:int(r.qty,0,o.sold,'returned qty')}});
 const rows=source.map(r=>{const o=observations.find(v=>v.link===r.order);if(!o)throw Error('missing linked observation');const inCohort=r.saleDay>=start&&r.saleDay<end,byCutoff=o.day<=cutoff;return {...r,returnDay:o.day,returned:o.qty,inCohort,byCutoff,classification:!inCohort?'outside cohort':!byCutoff?'after cutoff':'included'}});
 const sold=rows.reduce((n,r)=>n+(r.inCohort?r.sold:0),0),returned=rows.reduce((n,r)=>n+(r.classification==='included'?r.returned:0),0),outside=rows.reduce((n,r)=>n+(r.classification==='outside cohort'?r.returned:0),0),after=rows.reduce((n,r)=>n+(r.classification==='after cutoff'?r.returned:0),0),bps=sold?Math.floor(10000*returned/sold):null;
 const claimedSold=int(x.claimedSold,0,3000,'claimed sold'),claimedReturned=int(x.claimedReturned,0,3000,'claimed returned'),claimedBps=x.claimedBps===null?null:int(x.claimedBps,0,10000,'claimed bps'),matches=claimedSold===sold&&claimedReturned===returned&&claimedBps===bps;
 return {status:matches?'complete':'held',rows,sold,returned,bps,outside,after,claimedSold,claimedReturned,claimedBps,matches}
})}
