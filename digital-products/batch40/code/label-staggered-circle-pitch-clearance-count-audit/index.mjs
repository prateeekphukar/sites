import {hold,expectUnit,dim,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const W=dim(x.W,'W'),H=dim(x.H,'H'),d=dim(x.d,'d'),p=dim(x.p,'p'),v=dim(x.v,'v'),g=int(x.g,0,1000,'gap'),o=int(x.o,0,p-1,'offset'),clearance=d+g,near=Math.min(o,p-o);if(p<clearance||near*near+v*v<clearance*clearance||2*v<clearance)throw Error('invalid declared clearance');
 const A=W<d?0:Math.floor((W-d)/p)+1,B=W<d+o?0:Math.floor((W-d-o)/p)+1,R=H<d?0:Math.floor((H-d)/v)+1,total=A*Math.ceil(R/2)+B*Math.floor(R/2),actual={A,B,R,total},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,100000000,'claimed '+k);const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches?'complete':'held',clearance,near,actual,claims,matches}
})}
