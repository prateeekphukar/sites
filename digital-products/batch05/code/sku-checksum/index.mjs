import {object,arr} from '../common.mjs';
const valid=s=>typeof s==='string'&&s.length<=40&&/^[A-Z0-9]+(?:-[A-Z0-9]+)*$/.test(s);
// Simple rolling modulo-97 checksum, for internal labels; not a standard barcode.
function check(s){
  let state=0;
  for(const c of s)state=(state*37+c.charCodeAt(0))%97;
  return String(state).padStart(2,'0');
}
function labelPart(s){if(!valid(s))throw new Error('SKU must be uppercase ASCII A–Z, 0–9 with single internal hyphens; 1–40 chars');return s;}
export function run(input){
  const {skus=[],labels=[]}=object(input);
  arr(skus,'skus',0,500);arr(labels,'labels',0,500);
  if(!skus.length&&!labels.length)throw new Error('Provide at least one SKU or label');
  const seen=new Set(),generated=skus.map(s=>{
    const sku=labelPart(s);if(seen.has(sku))throw new Error('duplicate SKU in input');seen.add(sku);return {sku,label:sku+'~'+check(sku)};
  });
  const checked=labels.map((value,index)=>{
    if(typeof value!=='string'||value.length>43)return {index:index+1,valid:false,reason:'format'};
    const m=/^([A-Z0-9]+(?:-[A-Z0-9]+)*)~(\d{2})$/.exec(value);
    if(!m||!valid(m[1]))return {index:index+1,valid:false,reason:'format'};
    return {index:index+1,valid:check(m[1])===m[2],reason:check(m[1])===m[2]?'checksum-match':'checksum-mismatch'};
  });
  return {scheme:'PEEDEEFFF-INTERNAL-ROLL37-MOD97-v1',generated,checked,note:'Human-readable internal identifier only. This simple checksum can miss some errors and does not prove authenticity or uniqueness. Not a GS1, UPC, EAN, barcode or regulated identifier.'};
}
