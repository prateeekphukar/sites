import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,alias,nonneg,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const counter=alias(x.counter,'counter'),ids=new Set,ev=new Set,input=pair(x.observations,'observations');distinctAlias(input,'observation');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);if(r.counter!==counter)throw Error('wrong counter');return {observation:r.observation,generation:alias(r.generation,'generation'),sequence:int(r.sequence,1,1000000,'sequence'),value:nonneg(r.value,'value')}});
 const [a,b]=rows;if(a.sequence>=b.sequence)throw Error('observation order invalid');let pre,post;
 if(a.generation===b.generation){if(x.reset!==null&&x.reset!==undefined)throw Error('same generation must not have reset');if(b.value<a.value)throw Error('negative same-generation delta');pre=b.value-a.value;post=0}
 else{const r=x.reset;receipt(r,x,ids,ev);matchUnit(r,x);alias(r.reset,'reset alias');if([a.observation,b.observation].includes(r.reset))throw Error('reset alias conflicts');if(r.counter!==counter||r.fromObservation!==a.observation||r.toObservation!==b.observation||r.fromGeneration!==a.generation||r.toGeneration!==b.generation)throw Error('wrong reset linkage');int(r.sequence,a.sequence+1,b.sequence-1,'reset sequence');const terminal=nonneg(r.oldTerminal,'old terminal'),opening=nonneg(r.newOpening,'new opening');if(terminal<a.value||opening>b.value)throw Error('negative reset delta');pre=terminal-a.value;post=b.value-opening}
 const total=pre+post,claimedPre=nonneg(x.claimedPre,'claimed pre'),claimedPost=nonneg(x.claimedPost,'claimed post'),claimedTotal=int(x.claimedTotal,0,2000000,'claimed total'),matches=claimedPre===pre&&claimedPost===post&&claimedTotal===total;
 return {status:matches?'complete':'held',rows,pre,post,total,claimedPre,claimedPost,claimedTotal,matches}
})}
