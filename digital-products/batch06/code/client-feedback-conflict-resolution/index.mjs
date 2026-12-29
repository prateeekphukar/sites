import {object,id,version,arr,one,uniqueMap} from '../common.mjs';
const decisions=['accept','reject','revise','defer'];
export function run(input){
 const {topics,feedback}=object(input);
 const topicList=arr(topics,'topics',1).map(raw=>{
   const t=object(raw,'topic'),auth=arr(t.authorizedAuthorities,'authorizedAuthorities',1,50).map(x=>id(x,'authority'));
   if(new Set(auth).size!==auth.length)throw new Error('duplicate authority for topic');
   return {id:id(t.id,'topic ID'),decisionVersion:version(t.decisionVersion),authorizedAuthorities:auth};
 }),topicMap=uniqueMap(topicList,t=>t.id);
 const notes=arr(feedback,'feedback',0,500).map(raw=>{
   const f=object(raw,'feedback');return {id:id(f.id,'feedback ID'),topicId:id(f.topicId,'topicId'),authorityId:id(f.authorityId,'authorityId'),version:version(f.version),decision:one(f.decision,decisions,'decision')};
 });uniqueMap(notes,f=>f.id);
 const unknown=notes.filter(n=>!topicMap.has(n.topicId)).map(n=>n.id);
 const results=topicList.map(t=>{
   const relevant=notes.filter(f=>f.topicId===t.id),stale=relevant.filter(f=>f.version!==t.decisionVersion);
   const current=relevant.filter(f=>f.version===t.decisionVersion),authorized=current.filter(f=>t.authorizedAuthorities.includes(f.authorityId));
   const unauthorized=current.filter(f=>!t.authorizedAuthorities.includes(f.authorityId));
   const missing=t.authorizedAuthorities.filter(a=>!authorized.some(f=>f.authorityId===a));
   const candidates=[...new Set(authorized.map(f=>f.decision))],flags=[];
   if(unknown.length)flags.push('unmapped-feedback-needs-routing');
   if(unauthorized.length)flags.push('current-feedback-authority-disputed');
   if(missing.length)flags.push('missing-current-authority-feedback');
   if(candidates.length>1)flags.push('conflicting-current-decisions');
   if(!authorized.length)flags.push('no-authorized-current-feedback');
   return {topicId:t.id,decisionVersion:t.decisionVersion,status:flags.length?'hold-for-resolution':'declared-current-feedback-aligned',reportedAlignment:flags.length?null:candidates[0],flags,missingAuthorizedAuthorityIds:missing,unauthorizedCurrentFeedbackIds:unauthorized.map(f=>f.id),otherVersionFeedbackIds:stale.map(f=>f.id),currentAuthorizedFeedback:authorized.map(({id,authorityId,decision})=>({id,authorityId,decision}))};
 });
 return {results,unmappedFeedbackIds:unknown,note:'Alignment requires every supplied authorized authority to have current-version feedback and all such declarations to agree. No actual decision, change approval or conflict resolution made.'}
}
