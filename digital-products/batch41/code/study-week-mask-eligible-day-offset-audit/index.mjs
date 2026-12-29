import {hold,expectUnit,day,exactArray,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'day');const D=day(x.D,'D'),mask=exactArray(x.mask,7,'mask').map(v=>int(v,0,1,'mask bit')),K=int(x.K,1,1000,'K'),m=mask.reduce((n,v)=>n+v,0);if(m===0)throw Error('no allowed day');
 const q=Math.floor((K-1)/m),r=(K-1)%m+1;let seen=0,h=0;for(let offset=1;offset<=7;offset++){if(mask[(D+offset)%7]===1&&++seen===r){h=offset;break}}const elapsed=7*q+h,due=D+elapsed,actual={m,q,r,elapsed,due},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,107000,'claimed '+k);const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches?'complete':'held',D,mask,K,h,actual,claims,matches}
})}
