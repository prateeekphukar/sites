import {object,str,id,arr,date,optText,uniqueMap} from '../common.mjs';
export function run(input){
 object(input);const itemId=id(input.itemId,'itemId'),issueDate=date(input.issueDate,'issueDate'),purchaseDate=input.purchaseDate==null?null:date(input.purchaseDate,'purchaseDate'),issueDescription=optText(input.issueDescription,'issueDescription',1000),serial=optText(input.serial,'serial');
 const receipts=arr(input.receipts,'receipts',0,100).map((r)=>{object(r);return {id:id(r.id),itemId:id(r.itemId),date:date(r.date),reference:optText(r.reference,'reference'),serial:optText(r.serial,'serial')}});
 uniqueMap(receipts,r=>r.id);
 const issues=[];if(!purchaseDate)issues.push('purchase-date-missing');if(!issueDescription)issues.push('issue-description-missing');if(purchaseDate&&purchaseDate>issueDate)issues.push('purchase-after-issue');
 const matching=[],contradictory=[],unrelated=[];
 for(const r of receipts){if(r.itemId!==itemId){unrelated.push(r.id);continue}
 if((purchaseDate&&r.date!==purchaseDate)||r.date>issueDate||(serial&&r.serial&&serial!==r.serial)){contradictory.push(r.id);continue}
 if(r.reference&&(!serial||r.serial===serial))matching.push(r.id);
 }
 if(!matching.length)issues.push('matching-receipt-reference-missing');if(contradictory.length)issues.push('contradictory-receipt-data');
 return {itemId,status:issues.length?'hold':'ready-for-document-review',issues,matchingReceiptIds:matching,contradictoryReceiptIds:contradictory,unrelatedReceiptIds:unrelated,notice:'Supplied evidence references only; no receipt verification, warranty eligibility, claim, or entitlement determination.'}
}
