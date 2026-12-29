import {hold,exactArray,receipt,distinctAlias,unit,matchUnit,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 unit(x);const ids=new Set,ev=new Set,input=exactArray(x.lines,3,'lines');distinctAlias(input,'line');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {line:r.line,gross:nonneg(r.gross,'gross'),priority:int(r.priority,1,3,'priority'),claimedAllocation:nonneg(r.claimedAllocation,'claimed allocation'),claimedNet:nonneg(r.claimedNet,'claimed net')}});
 if(new Set(rows.map(r=>r.priority)).size!==3)throw Error('duplicate priority');
 const grossTotal=rows.reduce((s,r)=>s+r.gross,0);if(grossTotal===0)throw Error('zero gross total');const discount=int(x.discount,0,grossTotal,'discount');
 for(const r of rows){r.base=Math.floor(discount*r.gross/grossTotal);r.remainder=(discount*r.gross)%grossTotal}
 const leftover=discount-rows.reduce((s,r)=>s+r.base,0),wins=new Set([...rows].sort((a,b)=>b.remainder-a.remainder||a.priority-b.priority).slice(0,leftover).map(r=>r.line));
 for(const r of rows){r.bonus=wins.has(r.line)?1:0;r.allocation=r.base+r.bonus;r.net=r.gross-r.allocation;r.matches=r.claimedAllocation===r.allocation&&r.claimedNet===r.net}
 const claimedTotal=rows.reduce((s,r)=>s+r.claimedAllocation,0),allocatedTotal=rows.reduce((s,r)=>s+r.allocation,0);
 return {status:rows.every(r=>r.matches)?'complete':'held',grossTotal,discount,leftover,claimedTotal,allocatedTotal,rows}
})}
