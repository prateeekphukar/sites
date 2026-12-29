import {object,arr,id as baseId,bool,tuple,groups,duplicateSet,pct} from '../common.mjs';
function id(v,k='ID'){const s=baseId(v,k);if(s!==v)throw Error('alias must not have surrounding whitespace');return s}
export function run(input){
 const x=object(input),version=id(x.version);
 const requirements=arr(x.volumes,'volumes').map(r=>({volume:id(r.volume),edition:id(r.edition),required:bool(r.required,'required')}));
 const key=r=>tuple(r.volume,r.edition), requiredKeys=new Map(requirements.map(r=>[key(r),r]));const dupReq=duplicateSet(requirements,key);for(const r of requirements)if(r.required)requiredKeys.get(key(r)).required=true;
 const raw=arr(x.copies,'copies').map(object),dups=duplicateSet(raw,c=>c.copy), results=[],accepted=[];
 for(const c of raw){let reason=null;try{if(dups.has(id(c.copy)))throw Error('duplicate/reused copy');if(c.version!==version)throw Error('wrong version');id(c.evidence);id(c.volume);id(c.edition);if(!requiredKeys.has(key(c)))throw Error('unknown volume/edition');if(dupReq.has(key(c)))throw Error('duplicate requirement');if(!['owned','borrowed','wishlist','unknown'].includes(c.state))throw Error('invalid state');if(c.state==='unknown')throw Error('unknown ownership');if(c.state==='owned')accepted.push(c)}catch(e){reason=e.message}results.push({copy:c.copy??null,status:reason?'held':c.state,reason})}
 const covers=groups(accepted,key),volumes=[...requiredKeys].map(([k,r])=>({...r,status:dupReq.has(k)?'held':covers.has(k)?'covered':'missing'}));
 const required=volumes.filter(r=>r.required).length,covered=volumes.filter(r=>r.required&&r.status==='covered').length;
 return {version,required,covered,coveragePct:pct(covered,required),status:required===0?'held: zero required denominator':dupReq.size||results.some(r=>r.status==='held')||covered<required?'held':'complete',volumes,results};
}
