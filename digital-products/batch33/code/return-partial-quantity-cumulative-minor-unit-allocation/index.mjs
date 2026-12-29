import {hold,pair,receipt,distinctAlias,unit,matchUnit,alias,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 unit(x);const line=alias(x.line,'line'),net=nonneg(x.net,'net'),quantity=int(x.quantity,1,1000,'quantity'),ids=new Set,ev=new Set,events=pair(x.events,'events');distinctAlias(events,'event');
 const rows=events.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);if(r.line!==line)throw Error('wrong original line');return {event:r.event,sequence:int(r.sequence,1,1000000,'sequence'),qty:int(r.qty,0,quantity,'event quantity'),claimed:nonneg(r.claimed,'claimed')}});
 if(rows[0].sequence>=rows[1].sequence)throw Error('events not strictly chronological');const totalQty=rows.reduce((n,r)=>n+r.qty,0);if(totalQty>quantity)throw Error('quantity exceeds original');
 let cumul=0,previous=0;for(const r of rows){cumul+=r.qty;const current=Math.floor(net*cumul/quantity);r.cumulativeQty=cumul;r.cumulativeAllocation=current;r.allocation=current-previous;r.naive=Math.floor(net*r.qty/quantity);r.matches=r.claimed===r.allocation;previous=current}
 return {status:rows.every(r=>r.matches)?'complete':'held',line,net,quantity,totalQty,allocated:previous,residual:net-previous,rows}
})}
