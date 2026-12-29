import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'minute');const ids=new Set,ev=new Set,input=exactArray(x.items,3,'items');distinctAlias(input,'item');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {item:r.item,position:int(r.position,1,3,'position'),minutes:int(r.minutes,1,1000,'minutes'),priority:int(r.priority,0,100,'priority')}});if(new Set(rows.map(r=>r.position)).size!==3)throw Error('duplicate position');rows.sort((a,b)=>a.position-b.position);
 const cap=int(x.cap,0,3000,'cap');let best=null,feasibleMasks=0;for(let mask=0;mask<8;mask++){const chosen=rows.filter(r=>(mask&(1<<(r.position-1)))!==0),minutes=chosen.reduce((n,r)=>n+r.minutes,0),priority=chosen.reduce((n,r)=>n+r.priority,0),count=chosen.length;if(minutes>cap)continue;feasibleMasks++;if(!best||priority>best.priority||priority===best.priority&&(count>best.count||count===best.count&&(minutes<best.minutes||minutes===best.minutes&&mask<best.mask)))best={mask,priority,count,minutes}}
 const actual=best,claims={mask:int(x.claims?.mask,0,7,'mask'),priority:int(x.claims?.priority,0,300,'priority'),count:int(x.claims?.count,0,3,'count'),minutes:int(x.claims?.minutes,0,3000,'minutes')},matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches?'complete':'held',rows,cap,feasibleMasks,actual,claims,matches}
})}
