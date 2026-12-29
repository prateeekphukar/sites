import {object,id,str,version,arr,bool,one,uniqueMap} from '../common.mjs';
function optionalRef(x,label){return x===null||x===undefined?null:str(x,label,500)}
export function run(input){
 const {requirements,deliveries}=object(input);
 const req=uniqueMap(arr(requirements,'requirements',1).map(raw=>{
  const r=object(raw,'requirement');return {artifactId:id(r.artifactId),expectedVersion:version(r.expectedVersion),required:bool(r.required,'required'),requiresRetest:bool(r.requiresRetest,'requiresRetest')};
 }),r=>r.artifactId);
 const received=uniqueMap(arr(deliveries,'deliveries').map(raw=>{
  const d=object(raw,'delivery');
  const exceptions=arr(d.exceptions??[],'exceptions',0,200).map(raw=>{
   const e=object(raw,'exception');
   return {id:id(e.id),status:one(e.status,['open','fixed','waived'],'exception status'),fixReference:optionalRef(e.fixReference,'fixReference')};
  });
  uniqueMap(exceptions,e=>e.id);
  const retest=d.retest===null||d.retest===undefined?null:object(d.retest,'retest');
  const rt=retest?{status:one(retest.status,['pending','passed','failed'],'retest status'),artifactVersion:version(retest.artifactVersion),reference:optionalRef(retest.reference,'retest reference')}:null;
  return {artifactId:id(d.artifactId),version:version(d.version),exceptions,retest:rt}
 }),d=>d.artifactId);
 const artifacts=[];
 for(const [artifactId,r] of req){
   const d=received.get(artifactId),flags=[],exceptionReview=[];
   if(!d)flags.push('delivery-missing');
   else{
     if(d.version!==r.expectedVersion)flags.push('delivery-version-mismatch');
     for(const e of d.exceptions){
       const reasons=[];
       if(e.status!=='fixed')reasons.push('exception-'+e.status);
       if(e.status==='fixed'&&!e.fixReference)reasons.push('fix-reference-missing');
       if(reasons.length)exceptionReview.push({id:e.id,flags:reasons});
     }
     if(exceptionReview.length)flags.push('exception-review-needed');
     // Re-test after even a listed remediation, or if explicitly required by the handoff requirement.
     if(r.requiresRetest||d.exceptions.length||d.retest){
       if(!d.retest)flags.push('retest-missing');
       else{
        if(d.retest.status!=='passed')flags.push('retest-'+d.retest.status);
        if(d.retest.artifactVersion!==d.version||d.retest.artifactVersion!==r.expectedVersion)flags.push('retest-version-mismatch');
        if(!d.retest.reference)flags.push('retest-reference-missing');
       }
     }
   }
   artifacts.push({artifactId,required:r.required,expectedVersion:r.expectedVersion,receivedVersion:d?.version??null,exceptionReview,flags,declaredChecksClear:flags.length===0});
 }
 const unexpected=[...received.keys()].filter(k=>!req.has(k));
 const required=artifacts.filter(a=>a.required);
 const requiredClear=required.filter(a=>a.declaredChecksClear).length;
 return {status:unexpected.length||artifacts.some(a=>a.flags.length)||!required.length?'hold-for-review':'declared-handoff-metadata-clear',requiredArtifacts:required.length,requiredMetadataClear:requiredClear,allRequiredMetadataClear:required.length>0&&requiredClear===required.length,artifacts,unexpectedDeliveryIds:unexpected,note:'No evidence files opened. Flags screen declared versions, exception remediation references and retest metadata only; not actual remediation verification, release or handoff approval.'}
}
