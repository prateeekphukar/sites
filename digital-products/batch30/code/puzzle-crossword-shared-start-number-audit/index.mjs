import {hold,exactArray,receipt,pos,one,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const ids=new Set,evidence=new Set,seen=new Set;
 const rows=exactArray(x.entries,3,'entries').map(r=>{receipt(r,x,ids,evidence);const [row,col]=pos(r),direction=one(r.direction,['A','D'],'direction'),number=int(r.number,1,3,'number'),key=(row-1)*10+col;
 const directional=key+':'+direction;if(seen.has(directional))throw Error('duplicate same-direction start');seen.add(directional);return {id:r.id,row,col,direction,number,key}});
 const starts=[...new Set(rows.map(r=>r.key))].sort((a,b)=>a-b);
 const results=rows.map(({key,...r})=>({...r,expected:starts.indexOf(key)+1,matches:r.number===starts.indexOf(key)+1}));return {status:results.every(r=>r.matches)?'complete':'held',entryCount:3,distinctStarts:starts.length,rows:results}
})}
