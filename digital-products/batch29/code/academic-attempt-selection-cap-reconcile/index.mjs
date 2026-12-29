import {inventory,score,int,one,blank,receipt,alias,ratio} from '../common.mjs';
export function run(x){
 const a=inventory(x,'attempt',r=>{const sequence=int(r.sequence,1,100000,'sequence'),state=one(r.state,['GRADED','PENDING'],'state');if(state==='PENDING'){if(!blank(r.earned)||!blank(r.max))throw Error('pending must lack score');return {sequence,state,earned:null,max:null}}return {sequence,state,...score(r)}});
 const rule=one(x.rule,['LATEST_GRADED','HIGHEST_NORMALIZED'],'rule'),cap=int(x.cap,0,10000,'cap');let selected=null,raw=null,capped=null,reason=null;
 if(a.eligible){try{if(new Set(a.rows.map(r=>r.sequence)).size!==a.rows.length)throw Error('duplicate sequence');const s=a.rows.filter(r=>r.state==='GRADED').sort((p,q)=>rule==='LATEST_GRADED'?q.sequence-p.sequence:q.earned*p.max-p.earned*q.max||q.sequence-p.sequence)[0];if(!s)throw Error('no graded attempt');selected=s.item;raw=ratio(s.earned,s.max);capped=Math.min(raw.bps,cap);receipt(x);if(alias(x.recordedSelection)!==selected||int(x.recordedBps,0,10000,'reported bps')!==capped)throw Error('wrong recorded selection or cap')}catch(e){reason=e.message}}
 return {...a,selected,raw,capped,reason,status:a.eligible&&selected!==null&&!reason?'complete':'held'};
}
