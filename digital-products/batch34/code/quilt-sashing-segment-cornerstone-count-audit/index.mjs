import {hold,int,expectUnit} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const rows=int(x.rows,1,100,'rows'),columns=int(x.columns,1,100,'columns'),h=(rows-1)*columns,v=rows*(columns-1),corner=(rows-1)*(columns-1),claimedH=int(x.claimedH,0,10000,'claimed H'),claimedV=int(x.claimedV,0,10000,'claimed V'),claimedCorner=int(x.claimedCorner,0,10000,'claimed corner');
 const hMatches=h===claimedH,vMatches=v===claimedV,cornerMatches=corner===claimedCorner;return {status:hMatches&&vMatches&&cornerMatches?'complete':'held',rows,columns,h,v,corner,claimedH,claimedV,claimedCorner,hMatches,vMatches,cornerMatches}
})}
