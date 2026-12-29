import {object,id,str,arr,date,one,uniqueMap,optText} from '../common.mjs';
export function run(input){
 object(input);const use=object(input.plannedUse,'plannedUse'),assetId=id(use.assetId),version=id(use.permissionVersion),channel=id(use.channel),start=date(use.start),end=date(use.end);if(end<start)throw Error('planned interval reversed');
 const permissions=arr(input.permissions,'permissions',0,300).map(x=>{object(x);let from=date(x.from),through=date(x.through);if(through<from)throw Error('permission interval reversed');return {id:id(x.id),assetId:id(x.assetId),version:id(x.version),channels:arr(x.channels,'channels',1,80).map(y=>id(y)),from,through,status:one(x.status,['allow','deny','unknown'],'status'),reference:optText(x.reference,'reference')}});
 uniqueMap(permissions,x=>x.id);
 const applicable=permissions.filter(x=>x.assetId===assetId&&x.version===version&&x.channels.includes(channel)&&x.from<=end&&x.through>=start);
 const supportive=applicable.filter(x=>x.status==='allow'&&x.reference&&x.from<=start&&x.through>=end),adverse=applicable.filter(x=>x.status!=='allow'||!x.reference);
 const issues=[];if(!supportive.length)issues.push('full-interval-permission-reference-missing');if(adverse.length)issues.push('contradictory-or-unknown-scope');
 return {assetId,version,channel,status:issues.length?'hold':'metadata-in-scope',issues,supportingIds:supportive.map(x=>x.id),conflictingOrUnknownIds:adverse.map(x=>x.id),notice:'Supplied metadata comparison only; not a legal interpretation or permission grant.'}
}
