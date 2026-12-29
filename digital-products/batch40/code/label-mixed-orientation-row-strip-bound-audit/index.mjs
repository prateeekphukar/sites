import {hold,expectUnit,dim,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const W=dim(x.W,'W'),H=dim(x.H,'H'),a=dim(x.a,'a'),b=dim(x.b,'b'),g=int(x.g,0,1000,'gap'),cN=Math.floor((W+g)/(a+g)),cR=Math.floor((W+g)/(b+g)),nMax=Math.min(6,Math.floor((H+g)/(b+g))),rMax=Math.min(6,Math.floor((H+g)/(a+g))),YN=cN*nMax,YR=cR*rMax;
 let best=null;for(let i=0;i<=(cN===0?0:nMax);i++){const j=cR===0?0:Math.min(6,Math.floor((H+g-i*(b+g))/(a+g))),total=i*cN+j*cR;if(!best||total>best.total)best={i,j,total}}
 const actual={YN,YR,...best},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,k==='i'||k==='j'?6:120000,'claimed '+k);const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches?'complete':'held',cN,cR,actual,claims,matches}
})}
