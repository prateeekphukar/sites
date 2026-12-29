import {object,id,arr,str,optText,uniqueMap} from '../common.mjs';
export function run(input){
 object(input);const rubricVersion=id(input.rubricVersion,'rubricVersion'),assignmentVersion=id(input.assignmentVersion,'assignmentVersion'),requirements=arr(input.requirements,'requirements',1,100).map(x=>{object(x);return {id:id(x.id),name:str(x.name,'name'),expectedType:str(x.expectedType,'expectedType')}});
 const required=uniqueMap(requirements,x=>x.id);
 const attachments=arr(input.attachments,'attachments',0,200).map(x=>{object(x);return {id:id(x.id),requirementId:id(x.requirementId),type:str(x.type,'type'),version:id(x.version),reference:optText(x.reference,'reference')}});
 uniqueMap(attachments,x=>x.id);
 const receipt=input.receipt==null?null:object(input.receipt,'receipt');
 const issues=[],checks=[];
 for(const r of requirements){const rows=attachments.filter(x=>x.requirementId===r.id),valid=rows.filter(x=>x.reference&&x.version===assignmentVersion&&x.type===r.expectedType);
 if(valid.length!==1||rows.length!==1)issues.push('attachment-evidence:'+r.id);
 checks.push({requirementId:r.id,matchingEvidenceIds:valid.map(x=>x.id),otherIds:rows.filter(x=>!valid.includes(x)).map(x=>x.id)});}
 const extraAttachmentIds=attachments.filter(x=>!required.has(x.requirementId)).map(x=>x.id);if(extraAttachmentIds.length)issues.push('unmapped-attachment');
 let receiptMatches=false;
 if(receipt){receiptMatches=Boolean(optText(receipt.reference,'receipt reference')&&id(receipt.rubricVersion)===rubricVersion&&id(receipt.assignmentVersion)===assignmentVersion);}
 if(!receiptMatches)issues.push('receipt-missing-or-version-mismatch');
 return {rubricVersion,assignmentVersion,status:issues.length?'hold':'references-complete',issues,checks,extraAttachmentIds,receiptMatches,notice:'Checks supplied metadata references only; does not grade, verify actual files, or submit anything.'}
}
