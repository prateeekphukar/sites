import {object,id,arr,int,one,interval,uniqueMap} from '../common.mjs';
export function run(input){
 object(input);const bookingId=id(input.bookingId),currentVersion=int(input.currentVersion,1,1000000,'currentVersion'),rows=arr(input.slots,'slots',1,500).map(x=>{object(x);return {id:id(x.id),bookingId:id(x.bookingId),version:int(x.version,1,1000000,'version'),replacesId:x.replacesId==null?null:id(x.replacesId),status:one(x.status,['active','superseded','pending','cancelled'],'status'),...interval(x)}});
 uniqueMap(rows,x=>x.id);const issues=[],relevant=rows.filter(x=>x.bookingId===bookingId),unrelatedIds=rows.filter(x=>x.bookingId!==bookingId).map(x=>x.id),byVersion=new Map,active=relevant.filter(x=>x.status==='active');
 for(const x of relevant){if(byVersion.has(x.version))issues.push('duplicate-version:'+x.version);else byVersion.set(x.version,x);if(x.status==='pending')issues.push('pending-slot:'+x.id);if(x.version>currentVersion)issues.push('future-version:'+x.id)}
 if(active.length!==1)issues.push('active-slot-count:'+active.length);
 if(active.length===1&&active[0].version!==currentVersion)issues.push('active-version-mismatch');
 const root=byVersion.get(1);if(!root||root.replacesId!==null)issues.push('root-version-missing-or-invalid');
 if(currentVersion!==relevant.length)issues.push('version-chain-incomplete');
 for(const x of relevant){if(x.version>1){const prev=byVersion.get(x.version-1);if(!prev||prev.id!==x.replacesId)issues.push('replacement-link-mismatch:'+x.id)}if(x.version<currentVersion&&x.status!=='superseded')issues.push('prior-slot-not-superseded:'+x.id)}
 return {bookingId,currentVersion,status:issues.length?'hold':'recorded-chain-consistent',issues,activeId:issues.length?null:active[0].id,recordedActiveIds:active.map(x=>x.id),unrelatedIds,notice:'Reconciles supplied records only. No cancellation, confirmation, rescheduling, or calendar action.'}
}
