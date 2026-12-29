import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,dim,int,bool} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const ids=new Set,ev=new Set,input=pair(x.references,'references');distinctAlias(input,'reference');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);if(!['H','V'].includes(r.axis))throw Error('axis must be H or V');return {reference:r.reference,axis:r.axis,target:dim(r.target,'target'),measured:dim(r.measured,'measured')}});if(new Set(rows.map(r=>r.axis)).size!==2)throw Error('duplicate reference axis');
 const h=rows.find(r=>r.axis==='H'),v=rows.find(r=>r.axis==='V'),tx=h.target,ty=v.target,mx=h.measured,my=v.measured,t=int(x.t,0,10000,'tolerance bps'),xb=Math.floor(10000*mx/tx),yb=Math.floor(10000*my/ty),cross=Math.abs(mx*ty-my*tx),denom=tx*ty,within=cross*10000<=t*denom,actual={xb,yb,cross,denom,within},claims={};for(const k of ['xb','yb','cross','denom'])claims[k]=int(x.claims?.[k],0,100000000,'claimed '+k);claims.within=bool(x.claims?.within,'claimed within');const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches&&within?'complete':'held',rows,t,actual,claims,matches}
})}
