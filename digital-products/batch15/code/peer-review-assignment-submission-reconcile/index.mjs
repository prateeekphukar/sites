import {object,records,alias,instant,duplicateSet,groups,tuple,pct,heldCount} from '../common.mjs';
export function run(input){
 const x=object(input),version=alias(x.version),cutoff=instant(x.cutoff),assignments=records(x.assignments,'assignments'),subs=records(x.submissions,'submissions'),key=r=>tuple(r.reviewer??null,r.author??null,r.work??null,r.draft??null),aGroups=groups(assignments,key),sGroups=groups(subs,key),aIds=duplicateSet(assignments,a=>a.id),sIds=duplicateSet(subs,s=>s.id),evidence=duplicateSet(subs,s=>s.evidence),rows=[];
 for(const [k,as] of aGroups){const a=as[0];let reason=null,status='held';try{
 if(as.length!==1)throw Error('duplicate assignment');if(aIds.has(alias(a.id)))throw Error('duplicate assignment ID');alias(a.reviewer);alias(a.author);if(a.reviewer===a.author)throw Error('self pair');alias(a.work);alias(a.draft);if(a.version!==version)throw Error('wrong assignment version');const due=instant(a.due);
 const matches=sGroups.get(k)||[];if(matches.length!==1)throw Error(matches.length?'duplicate submission':'missing submission');const s=matches[0];if(sIds.has(alias(s.id))||evidence.has(alias(s.evidence)))throw Error('duplicate submission ID/evidence');if(s.assignment!==a.id||s.version!==version)throw Error('wrong assignment/version');const time=instant(s.time);if(time>cutoff)throw Error('after cutoff');if(time>due)throw Error('late submission');status='on-time';
 }catch(e){reason=e.message}rows.push({reviewer:a.reviewer??null,author:a.author??null,work:a.work??null,draft:a.draft??null,status,reason})}
 const extras=[...sGroups].filter(([k])=>!aGroups.has(k)).map(([,v])=>({reviewer:v[0].reviewer??null,author:v[0].author??null,work:v[0].work??null,draft:v[0].draft??null})),recorded=rows.filter(r=>r.status!=='held').length;
 return {version,required:rows.length,recorded,coveragePct:pct(recorded,rows.length),rows,extras,status:!rows.length||heldCount(rows)||extras.length?'held':'complete'};
}
