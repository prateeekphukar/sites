import {hold,grid} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const clues=grid(x.clues,0,4,'clues'),key=grid(x.key,1,4,'key'),perm=a=>[...a].sort((a,b)=>a-b).join(',')==='1,2,3,4',rows=[],columns=[],boxes=[],clueConflicts=[];let clueCount=0;
 for(let r=0;r<4;r++){rows.push(perm(key[r]));columns.push(perm(key.map(row=>row[r])));for(let c=0;c<4;c++)if(clues[r][c]!==0){clueCount++;if(clues[r][c]!==key[r][c])clueConflicts.push({row:r+1,col:c+1,clue:clues[r][c],key:key[r][c]})}}
 for(let r=0;r<4;r+=2)for(let c=0;c<4;c+=2)boxes.push(perm([key[r][c],key[r][c+1],key[r+1][c],key[r+1][c+1]]));
 return {status:rows.every(Boolean)&&columns.every(Boolean)&&boxes.every(Boolean)&&clueConflicts.length===0?'complete':'held',rows,columns,boxes,clueCount,clueConflicts}
})}
