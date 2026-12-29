import {hold,expectUnit,matchUnit,receipt,alias,day,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'day');const ids=new Set,ev=new Set,p=x.planned,a=x.actual;receipt(p,x,ids,ev);receipt(a,x,ids,ev);matchUnit(p,x);matchUnit(a,x);const plannedAlias=alias(p.anchor,'planned anchor'),actualAlias=alias(a.anchor,'actual anchor');if(plannedAlias===actualAlias)throw Error('duplicate anchor alias');
 const D0=day(p.day,'D0'),C=day(a.day,'C');if(C<D0)throw Error('actual before opening anchor');const i1=int(x.i1,1,365,'i1'),i2=int(x.i2,1,365,'i2'),F=D0+i1,N=F+i2,R=C+i2,drift=R-N,actual={F,N,R,drift},claims={};for(const k of ['F','N','R'])claims[k]=int(x.claims?.[k],0,100730,'claimed '+k);claims.drift=int(x.claims?.drift,-365,100000,'claimed drift');const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches?'complete':'held',plannedAlias,actualAlias,D0,C,i1,i2,actual,claims,matches}
})}
