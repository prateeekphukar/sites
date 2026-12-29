import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,nonneg} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const T=nonneg(x.T,'target'),ids=new Set,ev=new Set,input=exactArray(x.signatures,3,'signatures');distinctAlias(input,'signature');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const total=nonneg(r.total,'total'),held=nonneg(r.held,'held');if(held>total)throw Error('held exceeds total');return {signature:r.signature,total,held,usable:total-held}});
 const complete=Math.min(...rows.map(r=>r.usable)),shortfall=Math.max(0,T-complete);for(const r of rows){r.leftover=r.usable-complete;r.deficit=Math.max(0,T-r.usable)}
 return {status:shortfall?'held':'complete',T,rows,complete,shortfall}
})}
