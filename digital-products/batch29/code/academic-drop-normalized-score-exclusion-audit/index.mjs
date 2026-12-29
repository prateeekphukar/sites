import {inventory,score,int,bool,alias,receipt,ratio,one} from '../common.mjs';
export function run(x){
 const a=inventory(x,'score',r=>({...score(r),protected:bool(r.protected,'protected'),priority:int(r.priority,1,100000,'priority')}));
 one(x.rule,['DROP_ONE_LOWEST_NORMALIZED'],'rule');
 let before=null,after=null,dropped=null,reason=null;
 if(a.eligible){try{if(a.rows.length<2)throw Error('need retained item');if(new Set(a.rows.map(r=>r.priority)).size!==a.rows.length)throw Error('duplicate priority');const d=a.rows.filter(r=>!r.protected).sort((p,q)=>p.earned*q.max-q.earned*p.max||p.priority-q.priority)[0];if(!d)throw Error('no droppable item');const n=a.rows.reduce((s,r)=>s+r.earned,0),m=a.rows.reduce((s,r)=>s+r.max,0);before=ratio(n,m);after=ratio(n-d.earned,m-d.max);dropped=d.item;receipt(x);if(alias(x.recordedDrop)!==dropped)throw Error('wrong recorded exclusion')}catch(e){reason=e.message}}
 return {...a,before,after,dropped,reason,status:a.eligible&&dropped!==null&&!reason?'complete':'held'};
}
