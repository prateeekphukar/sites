import {object,arr,row,id,instant,optInstant,optText,one,groups,duplicateSet,tuple,pct} from '../common.mjs';
export function run(input){
 object(input);const cutoff=instant(input.cutoff,'cutoff');
 const documents=arr(input.documents,'documents').map(x=>{row(x);return {documentId:id(x.documentId),revision:id(x.revision),issuedAt:optInstant(x.issuedAt,'issued at'),issueEvidence:optText(x.issueEvidence,'issue evidence')}});
 const recipients=arr(input.recipients,'recipients').map(x=>{row(x);return {documentId:id(x.documentId),recipientId:id(x.recipientId)}});
 const receipts=arr(input.acknowledgements,'acknowledgements').map(x=>{row(x);return {recordId:id(x.recordId),documentId:id(x.documentId),recipientId:id(x.recipientId),revision:id(x.revision),receivedAt:optInstant(x.receivedAt,'received at'),ackAt:optInstant(x.ackAt,'ack at'),state:one(x.state,['acknowledged','unknown','declined'],'state'),evidence:optText(x.evidence,'evidence')}});
 const key=x=>tuple(x.documentId,x.recipientId),dm=groups(documents,x=>x.documentId),em=groups(recipients,key),rm=groups(receipts,key),dups=duplicateSet(receipts,x=>x.recordId),refs=duplicateSet(receipts.filter(x=>x.evidence),x=>x.evidence);
 const rows=[...em].map(([k,es])=>{
  const e=es[0],docs=dm.get(e.documentId)||[],doc=docs[0],rs=rm.get(k)||[],r=rs[0],reasons=[];
  if(es.length!==1)reasons.push('duplicate-recipient-assignment');
  if(docs.length!==1)reasons.push('missing-or-ambiguous-current-issue');
  if(doc&&(doc.issuedAt===null||doc.issuedAt>cutoff||!doc.issueEvidence))reasons.push('issue-evidence-or-date-invalid');
  if(rs.length!==1)reasons.push(rs.length?'ambiguous-ack-record':'missing-ack-record');
  if(rs.some(x=>dups.has(x.recordId)))reasons.push('duplicate-ack-id');
  if(rs.some(x=>x.evidence&&refs.has(x.evidence)))reasons.push('duplicate-ack-evidence');
  if(r){if(doc&&r.revision!==doc.revision)reasons.push('wrong-revision');
   if(r.state!=='acknowledged'||!r.evidence)reasons.push('ack-not-evidenced');
   if(r.receivedAt===null||r.ackAt===null||r.receivedAt>r.ackAt||r.ackAt>cutoff||doc&&doc.issuedAt!==null&&r.receivedAt<doc.issuedAt)reasons.push('chronology-invalid');
  }
  return {documentId:e.documentId,recipientId:e.recipientId,currentRevision:docs.length===1?doc.revision:null,status:reasons.length?'hold':'exact-ack-recorded',reasons};
 });
 const unmatchedRecordIds=receipts.filter(x=>!em.has(key(x))).map(x=>x.recordId),n=rows.filter(x=>x.status==='exact-ack-recorded').length;
 const unassignedDocumentIds=[...dm.keys()].filter(d=>!recipients.some(x=>x.documentId===d));
 return {rows,assignmentCount:rows.length,exactAcknowledged:n,ackPercent:pct(n,rows.length),unmatchedRecordIds,unassignedDocumentIds,gate:rows.length&&n===rows.length&&!unmatchedRecordIds.length&&!unassignedDocumentIds.length?'review-ready':'hold',notice:'Recorded recipient acknowledgement only; no assumption the document was read, understood or approved. No sending or compliance decision.'};
}
