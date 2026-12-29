import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,one} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'record');const ids=new Set,ev=new Set,rule=one(x.rule,['REVERSE','SAME'],'rule'),read=(list,k)=>{const rows=exactArray(list,3,k);distinctAlias(rows,'leaf');return rows.map((r,i)=>{receipt(r,x,ids,ev);matchUnit(r,x);if(r.position!==i+1)throw Error('pass positions must be ordered 1..3');return r.leaf})},first=read(x.first,'first'),second=read(x.second,'second');
 if(!second.every(v=>first.includes(v)))throw Error('second pass unknown leaf');const expected=rule==='REVERSE'?[...first].reverse():[...first],rows=expected.map((leaf,i)=>({position:i+1,expected:leaf,observed:second[i],matches:leaf===second[i]})),matches=rows.filter(r=>r.matches).length,mismatches=3-matches;
 return {status:mismatches?'held':'complete',rule,rows,matches,mismatches}
})}
