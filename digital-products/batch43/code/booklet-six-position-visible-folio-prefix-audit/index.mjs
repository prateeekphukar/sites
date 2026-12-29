import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'page');const start=int(x.start,1,1000000,'start'),ids=new Set,ev=new Set,input=exactArray(x.positions,6,'positions');distinctAlias(input,'positionAlias');let next=start;
 const rows=input.map((r,i)=>{receipt(r,x,ids,ev);matchUnit(r,x);if(r.position!==i+1)throw Error('positions must be ordered 1..6');const flag=int(r.flag,0,1,'flag'),expected=flag?next++:'BLANK',observed=r.observed==='BLANK'?'BLANK':int(r.observed,1,1000006,'observed folio');return {position:r.position,flag,expected,observed,matches:expected===observed}}),numbered=next-start,mismatches=rows.filter(r=>!r.matches).length;
 return {status:mismatches?'held':'complete',start,rows,numbered,next,mismatches}
})}
