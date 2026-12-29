import {object,records,alias,uniqueAliases,duplicateSet,groups,instant,int,heldCount} from '../common.mjs';
export function run(input){
 const x=object(input),version=alias(x.version),cutoff=instant(x.cutoff),guests=uniqueAliases(x.guests,'guests'),options=uniqueAliases(x.options,'options'),raw=records(x.responses,'responses'),ids=duplicateSet(raw,r=>r.id),dups=duplicateSet(raw,r=>r.guest),rows=[],confirmed=new Set,counts=new Map([...options].map(o=>[o,0]));
 for(const r of raw){let reason=null,status='held';try{const guest=alias(r.guest);if(!guests.has(guest))throw Error('unknown guest');if(ids.has(alias(r.id))||dups.has(guest))throw Error('duplicate response');if(r.version!==version)throw Error('wrong version');alias(r.evidence);if(instant(r.time)>cutoff)throw Error('after cutoff');
 if(r.state==='declined'){if(r.option!=null&&r.option!=='')throw Error('declined with meal option');confirmed.add(guest);status='declined'}
 else if(r.state==='confirmed'){const o=alias(r.option);if(!options.has(o))throw Error('unknown option');confirmed.add(guest);counts.set(o,counts.get(o)+1);status='confirmed'}
 else throw Error('unconfirmed response');
 }catch(e){reason=e.message}rows.push({guest:r.guest??null,status,reason})}
 const missingGuests=[...guests].filter(g=>!confirmed.has(g)),orders=records(x.orders,'orders'),orderGroups=groups(orders,o=>o.option),orderIds=duplicateSet(orders,o=>o.id),extras=[...orderGroups.keys()].filter(o=>!options.has(o));
 const reconciliation=[...counts].map(([option,expected])=>{let reason=null,recorded=null;try{const os=orderGroups.get(option)||[];if(os.length!==1)throw Error(os.length?'duplicate order':'missing order');const o=os[0];if(orderIds.has(alias(o.id)))throw Error('duplicate order ID');if(o.version!==version)throw Error('wrong order version');alias(o.evidence);recorded=int(o.count,0,500,'count');if(recorded!==expected)throw Error('count mismatch');if(missingGuests.length||heldCount(rows))throw Error('guest evidence unresolved')}catch(e){reason=e.message}return {option,expected,recorded,status:reason?'held':'matched',reason}});
 return {version,rows,missingGuests,reconciliation,extras,confirmed:rows.filter(r=>r.status==='confirmed').length,status:!guests.size||!options.size||missingGuests.length||heldCount(rows)||heldCount(reconciliation)||extras.length?'held':'complete'};
}
