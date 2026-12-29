import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,int,bool} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const ids=new Set,ev=new Set,input=pair(x.packs,'packs');distinctAlias(input,'pack');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {pack:r.pack,size:int(r.size,1,1000,'size'),cap:int(r.cap,0,6,'cap')}}),D=int(x.D,0,12000,'D'),[a,b]=rows;
 let best=null,examined=0;for(let i=0;i<=a.cap;i++)for(let j=0;j<=b.cap;j++){examined++;const total=i*a.size+j*b.size;if(total<D)continue;const excess=total-D,packCount=i+j;if(!best||excess<best.excess||excess===best.excess&&(packCount<best.packCount||packCount===best.packCount&&i<best.i))best={i,j,total,excess,packCount}}
 const feasible=best!==null,actual={i:best?.i??null,j:best?.j??null,total:best?.total??null,excess:best?.excess??null,feasible},claims={};for(const k of ['i','j','total','excess'])claims[k]=x.claims?.[k]===null?null:int(x.claims?.[k],0,k==='i'||k==='j'?6:12000,'claimed '+k);claims.feasible=bool(x.claims?.feasible,'claimed feasible');const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:feasible&&matches?'complete':'held',rows,D,examined,actual,claims,matches}
})}
