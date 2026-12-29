import {object,id,version,arr,one,uniqueMap} from '../common.mjs';
const action=['draft-response-for-review','escalate-for-review','hold'];
export function run(input){
 const {rules,activeVersions,cases}=object(input);
 const records=arr(rules,'rules',0,500).map(raw=>{
   const r=object(raw,'rule');return {id:id(r.id,'rule ID'),version:version(r.version),category:id(r.category,'category'),route:one(r.route,action,'route')};
 });
 const byKey=uniqueMap(records,r=>JSON.stringify([r.id,r.version]));
 const pins=new Map(),conflicts=new Set();
 for(const raw of arr(activeVersions,'activeVersions')){
   const p=object(raw,'version pin'),k=id(p.ruleId,'ruleId'),v=version(p.version);
   if(pins.has(k)&&pins.get(k)!==v)conflicts.add(k);
   else pins.set(k,v);
 }
 const missingPins=[...pins].filter(([k,v])=>!byKey.has(JSON.stringify([k,v]))).map(([ruleId,version])=>({ruleId,version}));
 const globalFlags=[];
 if(conflicts.size)globalFlags.push('conflicting-active-version-pins');
 if(missingPins.length)globalFlags.push('pinned-rule-version-not-supplied');
 const active=records.filter(r=>pins.get(r.id)===r.version&&!conflicts.has(r.id));
 const list=arr(cases,'cases',1).map(raw=>{
   const c=object(raw,'case');return {id:id(c.id,'case ID'),category:id(c.category,'category')};
 });uniqueMap(list,c=>c.id);
 const results=list.map(c=>{
   const flags=[...globalFlags],matching=active.filter(r=>r.category===c.category);
   const unpinned=[...new Set(records.filter(r=>r.category===c.category&&!pins.has(r.id)).map(r=>r.id))];
   if(unpinned.length)flags.push('relevant-unpinned-rules');
   if(!matching.length)flags.push('no-applicable-pinned-rule');
   const routes=[...new Set(matching.map(r=>r.route))];
   if(routes.length>1)flags.push('contradictory-routes');
   return {caseId:c.id,category:c.category,route:flags.length?'hold':routes[0],flags,applicableRuleVersions:matching.map(({id,version,route})=>({id,version,route})),unpinnedRuleIds:unpinned};
 });
 return {results,globalIssues:{conflictingRuleIds:[...conflicts],missingPinnedVersions:missingPins},note:'Routes are review suggestions derived exclusively from supplied exact category/rule/version labels. Hold on absent or conflicting policy context. No response generated, message sent, or actual escalation made.'}
}
