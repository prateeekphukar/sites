import {object,records,alias,uniqueAliases,duplicateSet,tuple,groups,pct,heldCount} from '../common.mjs';
export function run(input){
 const x=object(input),version=alias(x.version),people=uniqueAliases(x.people,'people'),tables=uniqueAliases(x.tables,'tables');
 const assignments=records(x.assignments,'assignments'),dups=duplicateSet(assignments,a=>a.person),ids=duplicateSet(assignments,a=>a.id),seated=new Map,declined=new Set,assignmentRows=[];
 for(const a of assignments){let reason=null;try{const p=alias(a.person);if(!people.has(p))throw Error('unknown person');if(ids.has(alias(a.id))||dups.has(p))throw Error('duplicate assignment');if(a.version!==version)throw Error('wrong version');alias(a.evidence);if(a.state==='declined'){if(a.table!=null&&a.table!=='')throw Error('declined with table');declined.add(p)}else{if(a.state!=='attending')throw Error('not confirmed attending');if(!tables.has(alias(a.table)))throw Error('unknown table');seated.set(p,a.table)}}catch(e){reason=e.message}assignmentRows.push({person:a.person??null,status:reason?'held':declined.has(a.person)?'declined':'recorded',reason})}
 const constraints=records(x.constraints,'constraints'),key=c=>tuple(...[c.a??null,c.b??null].sort()),pairs=groups(constraints,key),constraintIds=duplicateSet(constraints,c=>c.id),rows=[];
 for(const [pair,cs] of pairs){const c=cs[0];let reason=null;try{
 if(cs.length!==1)throw Error('duplicate/conflicting pair');if(constraintIds.has(alias(c.id)))throw Error('duplicate constraint ID');const a=alias(c.a),b=alias(c.b);
 if(a===b||!people.has(a)||!people.has(b))throw Error('self/unknown pair');if(c.version!==version)throw Error('wrong version');if(!['together','apart'].includes(c.rule))throw Error('invalid rule');alias(c.evidence);
 if(!seated.has(a)||!seated.has(b))throw Error('missing verified assignment');
 if((seated.get(a)===seated.get(b))!==(c.rule==='together'))throw Error('constraint violated');
 }catch(e){reason=e.message}rows.push({a:c.a??null,b:c.b??null,status:reason?'held':'matched',reason})}
 const missingPeople=[...people].filter(p=>!seated.has(p)&&!declined.has(p)),matched=rows.filter(r=>r.status==='matched').length;
 return {version,assignmentRows,missingPeople,rows,required:rows.length,matched,coveragePct:pct(matched,rows.length),status:!rows.length||missingPeople.length||heldCount(rows)||heldCount(assignmentRows)?'held':'complete'};
}
