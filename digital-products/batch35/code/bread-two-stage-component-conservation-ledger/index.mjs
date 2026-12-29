import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'g');const openingF=nonneg(x.openingF,'opening F'),openingW=nonneg(x.openingW,'opening W'),ids=new Set,ev=new Set,input=pair(x.stages,'stages');distinctAlias(input,'stage');let f=openingF,w=openingW,prev=0;
 const stages=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const sequence=int(r.sequence,1,1000000,'sequence');if(sequence<=prev)throw Error('stages not strictly chronological');prev=sequence;
 const removeF=nonneg(r.removeF,'remove F'),removeW=nonneg(r.removeW,'remove W'),addF=nonneg(r.addF,'add F'),addW=nonneg(r.addW,'add W'),claimedF=int(r.claimedF,0,3000000,'claimed F'),claimedW=int(r.claimedW,0,3000000,'claimed W'),priorF=f,priorW=w;
 if(removeF>f||removeW>w)throw Error('component removal exceeds prior');f=f-removeF+addF;w=w-removeW+addW;
 return {stage:r.stage,sequence,priorF,priorW,removeF,removeW,addF,addW,postF:f,postW:w,claimedF,claimedW,matches:f===claimedF&&w===claimedW}});
 return {status:stages.every(r=>r.matches)?'complete':'held',openingF,openingW,stages,finalF:f,finalW:w}
})}
