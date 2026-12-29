import {object,records,alias,ids,recordType,logical,groups,duplicateSet,instant,heldCount} from '../common.mjs';
export function run(input){
 const x=object(input),version=alias(x.version),cutoff=instant(x.cutoff),items=records(x.items,'items'),events=records(x.events,'events'),ig=groups(items.filter(r=>logical(r,['item'])),r=>r.item),eg=groups(events.filter(r=>logical(r,['item'])),r=>r.item),ii=duplicateSet(items,r=>r.id),ei=duplicateSet(events,r=>r.id),ee=duplicateSet(events,r=>r.evidence),rows=[];
 const unidentified=[...items.filter(r=>!logical(r,['item'])).map(r=>({type:'item',id:r.id??null})),...events.filter(r=>!logical(r,['item'])).map(r=>({type:'event',id:r.id??null}))];
 for(const [item,is] of ig){const it=is[0];let reason=null,state=null,location=null,observations=[];try{recordType(it,'authority');if(is.length!==1||ii.has(alias(it.id)))throw Error('duplicate item authority');if(it.version!==version)throw Error('wrong authority version');const owner=alias(it.owner),initial=alias(it.venue),allowed=new Set(ids(it.venues,'venues'));if(!allowed.has(initial)||allowed.has(owner)||allowed.has('SOLD')||owner==='SOLD')throw Error('invalid authority locations');alias(it.evidence);const start=instant(it.time);if(start>cutoff)throw Error('authority after cutoff');state='with-owner';location=owner;
 const prepared=(eg.get(item)||[]).map(e=>{let time=null;try{time=instant(e.time)}catch{}return {e,time}}),times=duplicateSet(prepared,p=>p.time);prepared.sort((a,b)=>(a.time??-Infinity)-(b.time??-Infinity));let blocked=false;
 for(const {e,time} of prepared){let issue=null;try{recordType(e,'event');if(ei.has(alias(e.id))||ee.has(alias(e.evidence)))throw Error('duplicate event ID/evidence');if(e.version!==version||e.owner!==owner)throw Error('wrong version/owner');if(time===null||time<start||time>cutoff)throw Error('outside event window');if(times.has(time))throw Error('conflicting timestamp');if(blocked)throw Error('prior chain unresolved');const from=alias(e.from),to=alias(e.to);if(from!==location)throw Error('from state mismatch');
 if(e.action==='intake'&&state==='with-owner'&&to===initial){state='in-custody';location=to}
 else if(e.action==='transfer'&&state==='in-custody'&&allowed.has(to)&&to!==from){location=to}
 else if(e.action==='sold'&&state==='in-custody'&&to==='SOLD'){state='sold';location=to}
 else if(e.action==='returned'&&state==='in-custody'&&to===owner){state='returned';location=to}
 else throw Error('invalid transition');
 }catch(err){issue=err.message;blocked=true}observations.push({id:e.id??null,status:issue?'held':'recorded',reason:issue})}
 if(blocked)throw Error('custody chain unresolved')
 }catch(err){reason=err.message}rows.push({item,owner:it.owner??null,state,location,status:reason?'held':'reconciled',reason,observations})}
 const extras=[...eg.keys()].filter(k=>!ig.has(k));return {version,rows,unidentified,extras,unclassifiedHeld:unidentified.length+extras.length,status:!rows.length||heldCount(rows)||unidentified.length||extras.length?'held':'complete'};
}
