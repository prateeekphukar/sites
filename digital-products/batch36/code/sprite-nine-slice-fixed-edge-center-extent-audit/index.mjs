import {hold,expectUnit,pixels,dimension,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'px');const sw=dimension(x.sourceW,'source W'),sh=dimension(x.sourceH,'source H'),tw=dimension(x.targetW,'target W'),th=dimension(x.targetH,'target H'),l=pixels(x.left,'left'),r=pixels(x.right,'right'),t=pixels(x.top,'top'),b=pixels(x.bottom,'bottom');
 const sourceCenterW=sw-l-r,sourceCenterH=sh-t-b,targetCenterW=tw-l-r,targetCenterH=th-t-b,sourceValid=sourceCenterW>0&&sourceCenterH>0,targetValid=targetCenterW>=0&&targetCenterH>=0;
 const actual={sourceCenterW,sourceCenterH,targetCenterW,targetCenterH},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,100000,'claimed '+k);
 const matches=Object.fromEntries(Object.keys(actual).map(k=>[k,actual[k]===claims[k]]));
 return {status:sourceValid&&targetValid&&Object.values(matches).every(Boolean)?'complete':'held',actual,claims,matches,sourceValid,targetValid}
})}
