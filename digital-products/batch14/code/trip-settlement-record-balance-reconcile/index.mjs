import {object,arr,id as baseId,int,instant,duplicateSet} from '../common.mjs';
function id(v,k='ID'){const s=baseId(v,k);if(s!==v)throw Error('alias must not have surrounding whitespace');return s}
export function run(input){
 const x=object(input),currency=id(x.currency),version=id(x.version),cutoff=instant(x.cutoff);
 if(!/^[A-Z]{3}$/.test(currency))throw Error('Three-letter currency required');id(x.approval);
 const opening=arr(x.opening,'opening',1).map(r=>[id(r.member),int(r.net,-1e12,1e12,'net')]);const nets=new Map(opening);
 if(nets.size!==opening.length||opening.reduce((a,r)=>a+r[1],0)!==0)throw Error('opening roster must be unique and net sum zero');
 const transfers=arr(x.transfers,'transfers').map(object), dups=duplicateSet(transfers,t=>t.id),evidence=duplicateSet(transfers,t=>t.evidence),results=[];
 for(const t of transfers){let reason=null;try{
 if(dups.has(id(t.id))||evidence.has(id(t.evidence)))throw Error('duplicate transfer/evidence');
 if(t.version!==version||t.currency!==currency)throw Error('wrong version/currency');
 if(instant(t.time)>cutoff)throw Error('after cutoff');const payer=id(t.payer),payee=id(t.payee);
 if(payer===payee||!nets.has(payer)||!nets.has(payee))throw Error('unknown/self transfer');
 const amount=int(t.amount,1,1e10,'amount');nets.set(payer,nets.get(payer)+amount);nets.set(payee,nets.get(payee)-amount);
 }catch(err){reason=err.message}results.push({id:t.id??null,status:reason?'held':'recorded',reason})}
 return {currency,version,results,nets:[...nets].map(([member,net])=>({member,net})),held:results.filter(r=>r.status==='held').length};
}
