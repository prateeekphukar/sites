import {object,arr,id as baseId,bool,groups,duplicateSet,pct} from '../common.mjs';
function id(v,k='ID'){const s=baseId(v,k);if(s!==v)throw Error('alias must not have surrounding whitespace');return s}
function value(v){if(typeof v!=='string'||v.length>500)throw Error('explicit text value required');return v}
export function run(input){
 const x=object(input),document=id(x.document),version=id(x.version),baseline=arr(x.fields,'fields').map(object),raw=arr(x.extracted,'extracted').map(object);
 const baselines=groups(baseline,r=>id(r.key)), observations=groups(raw,r=>id(r.key)),dups=duplicateSet(raw,r=>r.id),rows=[];
 for(const [key,bs] of baselines){let reason=null;const required=bs.map(b=>bool(b.required,'required')).some(Boolean);try{
 if(bs.length!==1)throw Error('duplicate baseline field');const b=bs[0];id(b.id);const expected=value(b.value);
 const obs=observations.get(key)||[];if(!obs.length&&!required){rows.push({key,required,status:'optional-not-observed',reason:null});continue}if(obs.length!==1)throw Error(obs.length?'duplicate extraction':'missing extraction');const o=obs[0];
 if(dups.has(id(o.id)))throw Error('duplicate extraction ID');if(o.document!==document||o.version!==version)throw Error('wrong document/version');id(o.evidence);
 if(value(o.value)!==expected)throw Error('value mismatch');
 }catch(e){reason=e.message}rows.push({key,required,status:reason?'held':'matched',reason})}
 const extras=[...observations.keys()].filter(k=>!baselines.has(k)),required=rows.filter(r=>r.required).length,matched=rows.filter(r=>r.required&&r.status==='matched').length;
 return {document,version,required,matched,coveragePct:pct(matched,required),rows,extras,status:!required||extras.length||rows.some(r=>r.status==='held')?'held':'complete'};
}
