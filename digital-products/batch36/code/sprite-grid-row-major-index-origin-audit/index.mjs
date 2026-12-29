import {hold,expectUnit,pixels,dimension,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'px');const w=dimension(x.width,'atlas width'),h=dimension(x.height,'atlas height'),cw=dimension(x.cellW,'cell W'),ch=dimension(x.cellH,'cell H'),l=pixels(x.left,'left'),r=pixels(x.right,'right'),t=pixels(x.top,'top'),b=pixels(x.bottom,'bottom'),gx=pixels(x.gapX,'gap X'),gy=pixels(x.gapY,'gap Y');
 const areaW=w-l-r,areaH=h-t-b;if(areaW<cw||areaH<ch)throw Error('no complete cell');
 const cols=Math.floor((areaW+gx)/(cw+gx)),rows=Math.floor((areaH+gy)/(ch+gy)),capacity=cols*rows,index=int(x.index,0,capacity-1,'zero-based index'),row=Math.floor(index/cols),col=index%cols,originX=l+col*(cw+gx),originY=t+row*(ch+gy);
 const actual={cols,rows,capacity,row,col,x:originX,y:originY},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,10000000000,'claimed '+k);
 const matches=Object.fromEntries(Object.keys(actual).map(k=>[k,actual[k]===claims[k]]));
 return {status:Object.values(matches).every(Boolean)?'complete':'held',index,actual,claims,matches}
})}
