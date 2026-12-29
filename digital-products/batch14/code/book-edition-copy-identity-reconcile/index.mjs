import {object,arr,id as baseId,tuple,duplicateSet,groups,one} from '../common.mjs';
function id(v,k='ID'){const s=baseId(v,k);if(s!==v)throw Error('alias must not have surrounding whitespace');return s}
function isbn(x){if(x==null||x==='')return null;if(typeof x!=='string')throw Error('invalid ISBN');const s=x.replace(/[ -]/g,'').toUpperCase();if(!/^\d{9}[\dX]$|^\d{13}$/.test(s))throw Error('invalid ISBN');return s}
export function run(input){
 const x=object(input), raw=arr(x.copies,'copies').map(object),dups=duplicateSet(raw,r=>r.copy);
 const rows=raw.map(r=>{try{
 const copy=id(r.copy),edition=id(r.edition),work=id(r.work),binding=id(r.binding),language=id(r.language),code=isbn(r.isbn),state=one(r.state,['owned','wishlist','unknown'],'state');id(r.evidence);
 return {copy,edition,key:tuple(work,binding,language),isbn:code,state,reason:dups.has(copy)?'duplicate copy':null};
 }catch(e){return {copy:r.copy??null,reason:e.message}}});
 const editions=groups(rows.filter(r=>r.edition),r=>r.edition), results=rows.map(r=>{
 let reason=r.reason;if(!reason){const peers=editions.get(r.edition);if(new Set(peers.map(p=>p.key)).size>1||new Set(peers.map(p=>p.isbn).filter(Boolean)).size>1)reason='conflicting edition metadata'}
 return {copy:r.copy,status:reason?'held':r.state,reason};
 });
 return {results,owned:results.filter(r=>r.status==='owned').length,held:results.filter(r=>r.status==='held').length};
}
