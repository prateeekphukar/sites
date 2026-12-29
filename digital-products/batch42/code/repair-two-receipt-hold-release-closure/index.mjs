import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,nonneg} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const order=nonneg(x.order,'order'),cancelled=nonneg(x.cancelled,'cancelled'),ids=new Set,ev=new Set,input=pair(x.receipts,'receipts');distinctAlias(input,'receipt');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const gross=nonneg(r.gross,'gross'),accepted=nonneg(r.accepted,'accepted'),held=nonneg(r.held,'held'),rejected=nonneg(r.rejected,'rejected'),release=nonneg(r.release,'release');if(accepted+held+rejected!==gross)throw Error('receipt partition mismatch');if(release>held)throw Error('release exceeds receipt hold');return {receipt:r.receipt,gross,accepted,held,rejected,release,usable:accepted+release,heldRemaining:held-release}});
 const gross=rows.reduce((n,r)=>n+r.gross,0),outstanding=order-gross-cancelled;if(outstanding<0)throw Error('gross plus cancelled exceeds order');
 const usable=rows.reduce((n,r)=>n+r.usable,0),heldRemaining=rows.reduce((n,r)=>n+r.heldRemaining,0),rejected=rows.reduce((n,r)=>n+r.rejected,0);
 return {status:'complete',rows,order,cancelled,gross,outstanding,usable,heldRemaining,rejected,partitionClosed:usable+heldRemaining+rejected===gross}
})}
