const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['catalog-channel-variant-key-crosswalk','catalog-channel-price-snapshot-reconcile','rental-turnover-window-task-time-evidence','rental-linen-state-count-reconcile','newsletter-issue-block-order-evidence','newsletter-link-slot-destination-reconcile'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [crosswalk,price,turn,linen,block,link]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('crosswalk exact and competing external claims; known missing admin and unknown extra',()=>{
 const x=execute(crosswalk);assert.deepEqual(routes(x),['matched','held','held','held','held']);assert.equal(x.requiredMappings,5);assert.equal(x.matchedCoverage,20);assert.equal(x.unclassifiedHeld,1);assert.equal(x.results[0].externalVariantAlias,'EXT-A');
});
test('crosswalk duplicate, stale revision/time and missing admin; same external alias distinct market allowed',()=>{
 const f=fixture(crosswalk),e=f.requiredMappings[0],r=f.channelRecords[0];
 for(const channelRecords of [[r,r],[{...r,version:'V0'}],[{...r,observedAt:'2027-01-19T00:00Z'}],[{...r,recordId:null}],[{...r,externalVariantAlias:null}]])assert.equal(execute(crosswalk,{...f,requiredMappings:[e],channelRecords}).results[0].route,'held');
 let x=execute(crosswalk,{...f,requiredMappings:[{...e,mappingRowId:null}],channelRecords:[r]});assert.equal(x.requiredMappings,1);assert.equal(x.matchedCoverage,0);
 x=execute(crosswalk,{...f,requiredMappings:[{...e,variantAlias:null}],channelRecords:[r]});assert.equal(x.matchedCoverage,null);
 x=execute(crosswalk,{...f,requiredMappings:[e,{...e,marketAlias:'MKT-B',mappingRowId:'NEW',requirementRef:'NEW'}],channelRecords:[r,{...r,marketAlias:'MKT-B',recordId:'NEW',evidenceRef:'NEW'}]});assert.deepEqual(routes(x),['matched','matched']);
});
test('price exact, signed difference, explicit zero, missing admin and mixed currency',()=>{
 const x=execute(price);assert.deepEqual(routes(x),['exact','mismatch','exact','held','held']);assert.deepEqual(x.results.map(r=>r.difference),[0,-50,0,null,null]);assert.equal(x.exactCoverage,40);assert.equal(x.comparablePrices,3);
});
test('price missing zero vs explicit, duplicate, unknown type, stale basis, wrong currency',()=>{
 const f=fixture(price),e=f.expectedPrices[0],r=f.priceSnapshots[0];
 for(const priceSnapshots of [[r,r],[{...r,amount:null}],[{...r,amount:-1}],[{...r,amount:0.5}],[{...r,priceType:'sale'}],[{...r,currency:'EUR'}],[{...r,version:'V0'}],[{...r,observedAt:'2027-01-19T00:00Z'}],[{...r,snapshotId:null}]])assert.equal(execute(price,{...f,expectedPrices:[e],priceSnapshots}).results[0].route,'held');
 let x=execute(price,{...f,expectedPrices:[{...e,priceRowId:null}],priceSnapshots:[r]});assert.equal(x.requiredPrices,1);assert.equal(x.exactCoverage,0);
 x=execute(price,{...f,expectedPrices:[{...e,productAlias:null}],priceSnapshots:[r]});assert.equal(x.exactCoverage,null);
});
test('turnover same resource overlap held, null and other resource accepted, missing admin counted',()=>{
 const x=execute(turn);assert.deepEqual(routes(x),['held','held','complete','complete','held']);assert.equal(x.requiredTasks,5);assert.equal(x.documentedCoverage,40);assert.equal(x.windowMinutes,180);assert.equal(x.recordedTaskMinutes,null);assert.equal(x.resourceOverlapWitnesses.length,1);
});
test('turnover exact adjacency and full set, nested overlap, reversed/zero/outside/stale, unknown resource',()=>{
 const f=fixture(turn),e=f.requiredTasks[0],r=f.taskRecords[0],e2=f.requiredTasks[1],r2=f.taskRecords[1];
 let x=execute(turn,{...f,requiredTasks:[e,e2],taskRecords:[r,{...r2,startAt:r.endAt,endAt:'2027-01-22T11:00Z'}]});assert.equal(x.completeEvidence,true);assert.equal(x.recordedTaskMinutes,120);
 for(const taskRecords of [[r,r],[{...r,endAt:r.startAt}],[{...r,endAt:'2027-01-22T08:00Z'}],[{...r,endAt:'2027-01-22T12:01Z'}],[{...r,version:'V0'}],[{...r,resourceAlias:null}],[{...r,recordId:null}]])assert.equal(execute(turn,{...f,requiredTasks:[e],taskRecords}).results[0].route,'held');
 x=execute(turn,{...f,requiredTasks:[e,e2,{...e,taskKey:'N',taskRowId:'NEW',requirementRef:'NEW'}],taskRecords:[{...r,endAt:'2027-01-22T11:30Z'},r2,{...r,taskKey:'N',recordId:'NEW',evidenceRef:'NEW',startAt:'2027-01-22T10:45Z',endAt:'2027-01-22T11:00Z'}]});assert.ok(x.results.every(y=>y.route==='held'));
 x=execute(turn,{...f,requiredTasks:[{...e,taskKey:null}],taskRecords:[r]});assert.equal(x.documentedCoverage,null);
});
test('linen all four buckets, explicit zero, mismatch and missing null',()=>{
 const x=execute(linen);assert.deepEqual(routes(x),['exact','mismatch','held']);assert.deepEqual(x.results.map(r=>r.observedSum),[10,5,null]);assert.deepEqual(x.results.map(r=>r.difference),[0,-3,null]);assert.deepEqual(x.results.map(r=>r.verifiedBuckets),[4,4,3]);assert.equal(x.results[0].observedBuckets.withdrawn,0);assert.equal(x.results[2].observedBuckets.withdrawn,null);
});
test('linen duplicate, wrong unit/revision, invalid value, unknown bucket, missing admin and all zero',()=>{
 const f=fixture(linen),d=f.declaredTotals[0],rs=f.bucketRecords.slice(0,4);
 for(const bucketRecords of [[...rs,rs[0]],[...rs.slice(0,3),{...rs[3],quantity:null}],[...rs.slice(0,3),{...rs[3],unit:'OTHER'}],[...rs.slice(0,3),{...rs[3],version:'V0'}],[...rs.slice(0,3),{...rs[3],quantity:-1}],[...rs,{...rs[0],recordId:'NEW',evidenceRef:'NEW',bucket:'UNKNOWN'}],[...rs.slice(0,3),{...rs[3],recordId:null}]]){const x=execute(linen,{...f,declaredTotals:[d],bucketRecords});assert.equal(x.results[0].route,'held');assert.equal(x.results[0].difference,null);}
 let x=execute(linen,{...f,declaredTotals:[{...d,totalRowId:null}],bucketRecords:rs});assert.equal(x.results[0].requiredBuckets,4);assert.equal(x.results[0].route,'held');
 x=execute(linen,{...f,declaredTotals:[{...d,declaredTotal:0}],bucketRecords:rs.map(r=>({...r,quantity:0}))});assert.equal(x.results[0].observedSum,0);assert.equal(x.results[0].difference,0);
});
test('block required role/order evidence and optional/excluded separate',()=>{
 const x=execute(block);assert.deepEqual(routes(x),['matched','mismatch','optional_absent','excluded','held']);assert.equal(x.requiredBlocks,3);assert.equal(x.requiredCoverage,100/3);assert.equal(x.optionalBlocks,1);assert.equal(x.excludedBlocks,1);assert.equal(x.unclassifiedHeld,1);
});
test('block repeated or conflicting ordinals, missing admin, excluded observed, unknown requirement and no required',()=>{
 const f=fixture(block),e=f.expectedBlocks[0],r=f.observedBlocks[0];
 for(const observedBlocks of [[r,r],[{...r,version:'V0'}],[{...r,ordinal:null}],[{...r,recordId:null}],[{...r,observedAt:'2027-01-19T00:00Z'}]])assert.equal(execute(block,{...f,expectedBlocks:[e],observedBlocks}).results[0].route,'held');
 let x=execute(block,{...f,expectedBlocks:[{...e,blockRowId:null}],observedBlocks:[r]});assert.equal(x.requiredBlocks,1);assert.equal(x.requiredCoverage,0);
 x=execute(block,{...f,expectedBlocks:[{...e,requirement:'excluded',ordinal:null}],observedBlocks:[r]});assert.equal(x.results[0].route,'held');assert.equal(x.requiredCoverage,null);
 x=execute(block,{...f,expectedBlocks:[{...e,requirement:'unknown'}],observedBlocks:[r]});assert.equal(x.requiredCoverage,null);
 x=execute(block,{...f,expectedBlocks:[{...e,requirement:'optional'}],observedBlocks:[]});assert.equal(x.requiredCoverage,null);assert.equal(x.reviewRequired,false);
});
test('link exact alias, wrong destination, no-link absent vs confirmed, missing admin count',()=>{
 const x=execute(link);assert.deepEqual(routes(x),['matched','held','excluded_no_observation','excluded_confirmed_no_link','held','held']);assert.equal(x.requiredLinkSlots,4);assert.equal(x.matchedCoverage,25);assert.equal(x.declaredNoLinkSlots,2);assert.equal(x.unclassifiedHeld,1);assert.deepEqual(x.results[1].mismatchFields,['targetAlias']);
});
test('link exact string not fuzzy, mismatched purpose, unexpected link, stale or duplicate and unknown expected',()=>{
 const f=fixture(link),e=f.expectedSlots[0],r=f.slotRecords[0];
 for(const slotRecords of [[r,r],[{...r,targetAlias:'target-a'}],[{...r,purposeAlias:'OTHER'}],[{...r,version:'V0'}],[{...r,recordId:null}],[{...r,observedAt:'2027-01-19T00:00Z'}]])assert.equal(execute(link,{...f,expectedSlots:[e],slotRecords}).results[0].route,'held');
 let x=execute(link,{...f,expectedSlots:[{...e,linkState:'no_link',targetAlias:null}],slotRecords:[r]});assert.equal(x.results[0].route,'held');assert.equal(x.matchedCoverage,null);
 x=execute(link,{...f,expectedSlots:[{...e,slotKey:null}],slotRecords:[r]});assert.equal(x.matchedCoverage,null);
});
test('all strict scope effective/cutoff with offset equivalence and malformed envelope',()=>{
 for(const s of slugs){const f=fixture(s);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);assert.throws(()=>execute(s,{...f,scope:{...f.scope,effectiveAt:'2027-02-01T00:00Z'}}),/effectiveAt/);assert.equal(execute(s,{...f,cutoff:'2027-01-31T17:30+05:30'}).cutoff,'2027-01-31T12:00Z');assert.throws(()=>evaluate(read(s).nodes[2].parameters.jsCode,[]),/envelope/);}
});
