import {hold,receipt,pos,one,letters} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const ids=new Set,evidence=new Set;
 const entry=(r,direction)=>{receipt(r,x,ids,evidence);one(r.direction,[direction],'direction');const [row,col]=pos(r),word=letters(r.word,2,8,'word');const endRow=row+(direction==='D'?word.length-1:0),endCol=col+(direction==='A'?word.length-1:0);if(endRow>10||endCol>10)throw Error('entry endpoint outside 10x10');return {row,col,word,endRow,endCol}};
 const a=entry(x.across,'A'),d=entry(x.down,'D'),crosses=d.col>=a.col&&d.col<=a.endCol&&a.row>=d.row&&a.row<=d.endRow;
 if(!crosses)return {status:'held',crosses:false,cell:null,acrossOffset:null,downOffset:null,acrossLetter:null,downLetter:null,matches:false};
 const ai=d.col-a.col,di=a.row-d.row,matches=a.word[ai]===d.word[di];
 return {status:matches?'complete':'held',crosses:true,cell:{row:a.row,col:d.col},acrossOffset:ai,downOffset:di,acrossLetter:a.word[ai],downLetter:d.word[di],matches}
})}
