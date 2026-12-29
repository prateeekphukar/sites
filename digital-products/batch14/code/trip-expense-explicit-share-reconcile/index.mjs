import {object,arr,id as baseId,int,duplicateSet} from '../common.mjs';
function id(v,k='ID'){const s=baseId(v,k);if(s!==v)throw Error('alias must not have surrounding whitespace');return s}
export function run(input){
 const x=object(input), version=id(x.version),currency=id(x.currency);if(!/^[A-Z]{3}$/.test(currency))throw Error('Three-letter currency required');
 const roster=arr(x.roster,'roster',1).map(id);if(new Set(roster).size!==roster.length)throw Error('duplicate roster');
 const expenses=arr(x.expenses,'expenses').map(object), duplicates=duplicateSet(expenses,e=>e.id), evidenceDuplicates=duplicateSet(expenses,e=>e.evidence);
 const nets=new Map(roster.map(p=>[p,0])), results=[];
 for(const e of expenses){let reason=null;try{
  const key=id(e.id);if(duplicates.has(key))throw Error('duplicate expense');if(evidenceDuplicates.has(id(e.evidence)))throw Error('duplicate expense evidence');if(e.version!==version||e.currency!==currency)throw Error('wrong version/currency');
  const payer=id(e.payer);if(!nets.has(payer))throw Error('unknown payer');id(e.evidence);const paid=int(e.paid,1,1e10,'paid');
  const shares=arr(e.shares,'shares',1).map(s=>[id(s.member),int(s.amount,0,1e10,'share')]);
  if(new Set(shares.map(s=>s[0])).size!==shares.length)throw Error('duplicate share');
  if(shares.length!==roster.length||shares.some(s=>!nets.has(s[0])))throw Error('missing/unknown participant');
  if(shares.reduce((a,s)=>a+s[1],0)!==paid)throw Error('share sum mismatch');
  nets.set(payer,nets.get(payer)+paid);for(const [p,a] of shares)nets.set(p,nets.get(p)-a);
 }catch(err){reason=err.message}results.push({id:e.id??null,status:reason?'held':'recorded',reason})}
 return {currency,version,results,nets:[...nets].map(([member,net])=>({member,net})),held:results.filter(r=>r.status==='held').length};
}
