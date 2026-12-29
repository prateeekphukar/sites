import {object,id,str,arr,optText,uniqueMap} from '../common.mjs';
export function run(input){
 object(input);const assets=arr(input.assets,'assets',0,300).map(x=>{object(x);return {id:id(x.id),title:optText(x.title,'title'),creator:optText(x.creator,'creator'),source:optText(x.source,'source',1000),creditText:optText(x.creditText,'creditText',1000)}});
 const map=uniqueMap(assets,x=>x.id),uses=arr(input.uses,'uses',0,500).map(x=>{object(x);return {id:id(x.id),assetId:id(x.assetId),placement:str(x.placement,'placement'),renderedCredit:optText(x.renderedCredit,'renderedCredit',1000)}});
 uniqueMap(uses,x=>x.id);
 const review=uses.map(x=>{const a=map.get(x.assetId),issues=[];if(!a)issues.push('asset-record-missing');else{for(const k of ['title','creator','source','creditText'])if(!a[k])issues.push(k+'-missing');if(!x.renderedCredit)issues.push('placed-credit-missing');else if(a.creditText&&x.renderedCredit!==a.creditText)issues.push('placed-credit-text-mismatch')}return {id:x.id,assetId:x.assetId,placement:x.placement,status:issues.length?'hold':'supplied-credit-matches',issues}});
 return {status:!uses.length||review.some(x=>x.issues.length)?'hold':'references-complete',review,unusedAssetIds:assets.filter(a=>!uses.some(x=>x.assetId===a.id)).map(x=>x.id),notice:'Exact supplied credit text compared with placed text; does not infer licensing terms or verify sources.'}
}
