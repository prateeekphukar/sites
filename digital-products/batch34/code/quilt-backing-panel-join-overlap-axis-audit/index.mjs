import {hold,exactArray,pair,receipt,distinctAlias,expectUnit,matchUnit,positive,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const ids=new Set,ev=new Set,input=exactArray(x.panels,3,'panels');distinctAlias(input,'panel');const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {panel:r.panel,width:positive(r.width,'panel width'),height:positive(r.height,'panel height')}});
 const [a,b]=pair(x.overlaps,'overlaps').map(v=>nonneg(v,'overlap'));if(a>=Math.min(rows[0].width,rows[1].width)||b>=Math.min(rows[1].width,rows[2].width)||a+b>=rows[1].width)throw Error('overlap invalid for adjacent widths or middle width');
 const grossW=rows.reduce((n,r)=>n+r.width,0),netW=grossW-a-b,netH=Math.min(...rows.map(r=>r.height)),targetW=positive(x.targetW,'target W'),targetH=positive(x.targetH,'target H'),claimedW=int(x.claimedW,1,3000000,'claimed W'),claimedH=positive(x.claimedH,'claimed H'),claimMatches=claimedW===netW&&claimedH===netH,widthDelta=netW-targetW,heightDelta=netH-targetH;
 return {status:claimMatches&&widthDelta>=0&&heightDelta>=0?'complete':'held',rows,overlaps:[a,b],grossW,netW,netH,claimedW,claimedH,claimMatches,targetW,targetH,widthDelta,heightDelta}
})}
