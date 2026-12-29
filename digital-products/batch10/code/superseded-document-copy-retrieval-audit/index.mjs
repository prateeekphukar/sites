import {object,arr,row,id,instant,optInstant,optText,one,groups,duplicateSet,pct} from '../common.mjs';
export function run(input){
 object(input);const cutoff=instant(input.cutoff,'cutoff');
 const documents=arr(input.documents,'documents').map(x=>{row(x);return {documentId:id(x.documentId),currentRevision:id(x.currentRevision),issuedAt:optInstant(x.issuedAt,'issued at'),issueEvidence:optText(x.issueEvidence,'issue evidence')}});
 const copies=arr(input.copies,'copies').map(x=>{row(x);return {copyId:id(x.copyId),documentId:id(x.documentId),oldRevision:id(x.oldRevision),location:id(x.location)}});
 const records=arr(input.retrievals,'retrievals').map(x=>{row(x);return {recordId:id(x.recordId),copyId:id(x.copyId),documentId:id(x.documentId),oldRevision:id(x.oldRevision),state:one(x.state,['withdrawn','replaced','unknown','reported-missing'],'state'),replacementRevision:optText(x.replacementRevision,'replacement revision'),at:optInstant(x.at,'record at'),evidence:optText(x.evidence,'evidence')}});
 const dm=groups(documents,x=>x.documentId),cm=groups(copies,x=>x.copyId),rm=groups(records,x=>x.copyId),dup=duplicateSet(records,x=>x.recordId),ref=duplicateSet(records.filter(x=>x.evidence),x=>x.evidence);
 const rows=[...cm].map(([copyId,cs])=>{
  const c=cs[0],docs=dm.get(c.documentId)||[],d=docs[0],rs=rm.get(copyId)||[],r=rs[0],reasons=[];
  if(cs.length!==1)reasons.push('duplicate-copy-id');
  if(docs.length!==1||d.issuedAt===null||d.issuedAt>cutoff||!d.issueEvidence)reasons.push('current-issue-unverified');
  if(d&&c.oldRevision===d.currentRevision)reasons.push('copy-not-superseded');
  if(rs.length!==1)reasons.push(rs.length?'ambiguous-retrieval':'missing-retrieval');
  if(rs.some(x=>dup.has(x.recordId)))reasons.push('duplicate-retrieval-id');
  if(rs.some(x=>x.evidence&&ref.has(x.evidence)))reasons.push('duplicate-retrieval-evidence');
  if(r){if(r.documentId!==c.documentId||r.oldRevision!==c.oldRevision)reasons.push('copy-version-mismatch');
   if(!['withdrawn','replaced'].includes(r.state)||!r.evidence)reasons.push('retrieval-not-evidenced');
   if(r.state==='replaced'&&(!d||r.replacementRevision!==d.currentRevision)||r.state==='withdrawn'&&r.replacementRevision!==null)reasons.push('replacement-revision-mismatch');
   if(r.at===null||r.at>cutoff||d&&d.issuedAt!==null&&r.at<d.issuedAt)reasons.push('chronology-invalid');}
  return {copyId,documentId:c.documentId,location:c.location,status:reasons.length?'hold':'retrieval-recorded',reasons};
 });
 const unmatchedRecordIds=records.filter(x=>!cm.has(x.copyId)).map(x=>x.recordId),n=rows.filter(x=>x.status==='retrieval-recorded').length;
 return {rows,knownCopyCount:rows.length,retrievalRecorded:n,knownCopyCoveragePercent:pct(n,rows.length),unmatchedRecordIds,gate:rows.length&&n===rows.length&&!unmatchedRecordIds.length?'known-register-review-ready':'hold',notice:'Only known supplied copies reviewed. No file deletion, access change, assertion all actual copies are removed, or compliance certification.'};
}
