import {hold,exactArray,letters,int,one,receipt} from '../common.mjs';
const directions={N:[-1,0],NE:[-1,1],E:[0,1],SE:[1,1],S:[1,0],SW:[1,-1],W:[0,-1],NW:[-1,-1]};
export function run(x){return hold(x,()=>{
 const grid=exactArray(x.grid,4,'grid').map(r=>letters(r,4,4,'grid row')),target=letters(x.target,3,3,'target');if(target[0]===target[2])throw Error('target first and last must differ');
 receipt(x.claim,x,new Set,new Set);const row=int(x.claim.row,1,4,'claimed row'),col=int(x.claim.col,1,4,'claimed col'),direction=one(x.claim.direction,Object.keys(directions),'claimed direction');
 const [dr,dc]=directions[direction],valid=(r,c)=>r>=0&&r<4&&c>=0&&c<4;if(!valid(row-1+2*dr,col-1+2*dc))throw Error('claimed path outside grid');
 let scanned=0;const matches=[];for(let r=0;r<4;r++)for(let c=0;c<4;c++)for(const [dir,[a,b]] of Object.entries(directions)){if(!valid(r+2*a,c+2*b))continue;scanned++;const word=[0,1,2].map(j=>grid[r+j*a][c+j*b]).join('');if(word===target)matches.push({row:r+1,col:c+1,direction:dir})}
 const claimMatches=matches.some(p=>p.row===row&&p.col===col&&p.direction===direction);return {status:matches.length===1&&claimMatches?'complete':'held',scanned,occurrences:matches.length,matches,claimMatches}
})}
