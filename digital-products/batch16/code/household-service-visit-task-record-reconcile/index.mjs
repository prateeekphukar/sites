import {object,records,alias,recordType,logical,keyOf,groups,duplicateSet,heldCount,pct,instant} from '../common.mjs';
export function run(input){
 const x=object(input),version=alias(x.version),cutoff=instant(x.cutoff),required=records(x.required,'required'),observed=records(x.observed,'observed'),fields=['visit','task'],key=r=>keyOf(r,fields),req=groups(required.filter(r=>logical(r,fields)),key),obs=groups(observed.filter(r=>logical(r,fields)),key),ri=duplicateSet(required,r=>r.id),oi=duplicateSet(observed,r=>r.id),oe=duplicateSet(observed,r=>r.evidence),rows=[];
 const unidentified=[...required.filter(r=>!logical(r,fields)).map(r=>({type:'required',id:r.id??null})),...observed.filter(r=>!logical(r,fields)).map(r=>({type:'observed',id:r.id??null}))];
 for(const [k,rs] of req){const r=rs[0];let reason=null;try{recordType(r,'required');if(rs.length!==1||ri.has(alias(r.id)))throw Error('duplicate required task');alias(r.item);if(r.version!==version)throw Error('wrong required version');
 const oo=obs.get(k)||[];if(oo.length!==1)throw Error(oo.length?'duplicate/conflicting observation':'missing observation');const o=oo[0];recordType(o,'observation');if(oi.has(alias(o.id))||oe.has(alias(o.evidence)))throw Error('duplicate observation ID/evidence');if(o.version!==version||o.item!==r.item)throw Error('wrong item/version');if(instant(o.time)>cutoff)throw Error('after cutoff');if(o.state!=='completed')throw Error('not explicitly completed');
 }catch(e){reason=e.message}rows.push({visit:r.visit,task:r.task,status:reason?'held':'documented',reason})}
 const extras=[...obs.keys()].filter(k=>!req.has(k)).map(k=>JSON.parse(k)),documented=rows.filter(r=>r.status==='documented').length;
 return {version,required:rows.length,documented,coveragePct:pct(documented,rows.length),rows,unidentified,extras,unclassifiedHeld:unidentified.length+extras.length,status:!rows.length||heldCount(rows)||unidentified.length||extras.length?'held':'complete'};
}
