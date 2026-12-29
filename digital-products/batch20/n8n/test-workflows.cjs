const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['workout-planned-set-record-coverage','workout-external-load-volume-reconcile','travel-booking-revision-field-reconcile','travel-accommodation-night-coverage-audit','wardrobe-outfit-item-availability-audit','wardrobe-item-wear-day-count-reconcile'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [sets,load,booking,nights,outfit,wear]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('sets explicit zero performed and skipped, missing/admin-held required denominator and optional absent',()=>{
 const x=execute(sets);assert.deepEqual(routes(x),['recorded_performed','recorded_skipped','held','held','optional_absent']);assert.equal(x.requiredSets,4);assert.equal(x.recordedEvidenceCoverage,50);assert.equal(x.performedCoverage,25);assert.equal(x.results[0].repetitions,0);assert.equal(x.results[1].state,'skipped');assert.equal(x.unclassifiedHeld,1);
});
test('sets duplicate, missing reps, invalid skipped count, stale version, missing admin and unknown required',()=>{
 const f=fixture(sets),e=f.expectedSets[0],r=f.setRecords[0];
 for(const setRecords of [[r,r],[{...r,repetitions:null}],[{...r,state:'skipped',repetitions:1}],[{...r,repetitions:-1}],[{...r,repetitions:0.5}],[{...r,routineRevision:'R0'}],[{...r,observedAt:'2027-01-19T00:00Z'}],[{...r,recordId:null}]])assert.equal(execute(sets,{...f,expectedSets:[e],setRecords}).results[0].route,'held');
 let x=execute(sets,{...f,expectedSets:[{...e,setRowId:null}],setRecords:[r]});assert.equal(x.requiredSets,1);assert.equal(x.recordedEvidenceCoverage,0);
 x=execute(sets,{...f,expectedSets:[{...e,setKey:null}],setRecords:[r]});assert.equal(x.recordedEvidenceCoverage,null);
 x=execute(sets,{...f,expectedSets:[{...e,requirement:'unknown'}],setRecords:[r]});assert.equal(x.performedCoverage,null);
});
test('load exact same-unit arithmetic, explicit zero, signed mismatch, missing admin held',()=>{
 const x=execute(load);assert.deepEqual(routes(x),['exact','mismatch','exact','held']);assert.deepEqual(x.results.map(r=>r.calculatedVolume),[30,15,0,null]);assert.deepEqual(x.results.map(r=>r.difference),[0,-5,0,null]);assert.deepEqual(x.results.map(r=>r.requiredSets),[2,1,1,1]);assert.equal(x.results[1].massUnit,'lb');
});
test('load invalid unit or missing zero, duplicate set, extra, stale version, zero reps, absent evidence',()=>{
 const f=fixture(load),c=f.contexts[0],rs=f.sets.slice(0,2);
 for(const sets of [[...rs,rs[0]],rs.slice(0,1),[rs[0],{...rs[1],externalLoad:null}],[rs[0],{...rs[1],massUnit:'lb'}],[rs[0],{...rs[1],repetitions:1.5}],[rs[0],{...rs[1],version:'V0'}],[...rs,{...rs[0],setKey:'EXTRA',setRecordId:'NEW',evidenceRef:'NEW'}]]){const x=execute(load,{...f,contexts:[c],sets});assert.equal(x.results[0].route,'held');assert.equal(x.results[0].difference,null);}
 let x=execute(load,{...f,contexts:[{...c,contextRowId:null}],sets:rs});assert.equal(x.results[0].requiredSets,2);assert.equal(x.results[0].route,'held');
 x=execute(load,{...f,contexts:[{...c,expectedSetKeys:['S1'],reportedVolume:0}],sets:[{...rs[0],repetitions:0}]});assert.equal(x.results[0].calculatedVolume,0);assert.equal(x.results[0].difference,0);
});
test('booking normalized offset instants, exact explicit not booked, time mismatch, stale revision',()=>{
 const x=execute(booking);assert.deepEqual(routes(x),['exact','mismatch','exact','held','held','held']);assert.equal(x.requiredBookings,6);assert.equal(x.exactCoverage,100/3);assert.deepEqual(x.results[1].mismatches,['serviceEnd']);assert.equal(x.results[2].observedState,'not_booked');assert.equal(x.results[5].observedState,null);
});
test('booking duplicate, naive timestamp, revision mismatch, invalid non-time fields and missing expected admin',()=>{
 const f=fixture(booking),e=f.expectedBookings[0],r=f.bookingRecords[0];
 for(const bookingRecords of [[r,r],[{...r,serviceStart:'2027-02-10T04:30'}],[{...r,serviceEnd:r.serviceStart}],[{...r,reservationRevision:'R1'}],[{...r,timeMode:'non_time'}],[{...r,state:'not_booked'}],[{...r,observedAt:'2027-01-19T00:00Z'}],[{...r,recordId:null}]])assert.equal(execute(booking,{...f,expectedBookings:[e],bookingRecords}).results[0].route,'held');
 let x=execute(booking,{...f,expectedBookings:[{...e,bookingRowId:null}],bookingRecords:[r]});assert.equal(x.requiredBookings,1);assert.equal(x.exactCoverage,0);
 x=execute(booking,{...f,expectedBookings:[{...e,bookingKey:null}],bookingRecords:[r]});assert.equal(x.exactCoverage,null);
});
test('lodging union known gap overlap, nonconfirmed separate and held verified coverage',()=>{
 const x=execute(nights);assert.deepEqual(routes(x),['held','held','complete','held']);assert.equal(x.declaredNights,6);assert.equal(x.knownConfirmedUnionNights,5);assert.equal(x.knownGapNights,1);assert.equal(x.overlapNights,1);assert.equal(x.verifiedCoveredNights,null);assert.deepEqual(x.gaps,[{start:'2027-02-14',end:'2027-02-15',nights:1}]);
});
test('lodging adjacent intervals, zero declared nights, duplicate/reversed/outside and unknown',()=>{
 const f=fixture(nights),r=f.lodgingRecords[0],s=f.lodgingRecords[1];
 let x=execute(nights,{...f,lodgingRecords:[r,{...s,startDate:r.endDate,endDate:f.scope.endDate}]});assert.equal(x.verifiedCoveredNights,6);assert.equal(x.coverage,100);
 for(const lodgingRecords of [[r,r],[{...r,endDate:r.startDate}],[{...r,startDate:'2027-02-09'}],[{...r,endDate:'2027-02-17'}],[{...r,referenceAlias:null}],[{...r,version:'V0'}],[{...r,recordId:null}]]){const y=execute(nights,{...f,lodgingRecords});assert.equal(y.results[0].route,'held');assert.equal(y.verifiedCoveredNights,null);}
 x=execute(nights,{...f,scope:{...f.scope,endDate:f.scope.startDate},lodgingRecords:[]});assert.equal(x.declaredNights,0);assert.equal(x.verifiedCoveredNights,0);assert.equal(x.coverage,null);
 x=execute(nights,{...f,lodgingRecords:[{...r,lodgingKey:null}]});assert.equal(x.unclassifiedHeld,1);assert.equal(x.verifiedCoveredNights,null);
});
test('outfit recorded availability states, stale asset, known admin and optional absent',()=>{
 const x=execute(outfit);assert.deepEqual(routes(x),['matched','unavailable','held','held','optional_absent']);assert.equal(x.requiredItems,4);assert.equal(x.availableCoverage,25);assert.equal(x.results[1].state,'laundry');assert.equal(x.unclassifiedHeld,1);
});
test('outfit duplicate, unknown state or missing admin, stale evidence and asset, optional excluded',()=>{
 const f=fixture(outfit),e=f.expectedItems[0],r=f.inventoryRecords[0];
 for(const inventoryRecords of [[r,r],[{...r,state:null}],[{...r,assetRevision:'R0'}],[{...r,recordId:null}],[{...r,outfitDate:'2027-02-02'}],[{...r,observedAt:'2027-01-19T00:00Z'}]])assert.equal(execute(outfit,{...f,expectedItems:[e],inventoryRecords}).results[0].route,'held');
 let x=execute(outfit,{...f,expectedItems:[{...e,itemRowId:null}],inventoryRecords:[r]});assert.equal(x.requiredItems,1);assert.equal(x.availableCoverage,0);
 x=execute(outfit,{...f,expectedItems:[{...e,itemAlias:null}],inventoryRecords:[r]});assert.equal(x.availableCoverage,null);
 x=execute(outfit,{...f,expectedItems:[{...e,requirement:'optional'}],inventoryRecords:[r]});assert.equal(x.requiredItems,0);assert.equal(x.availableCoverage,null);
});
test('wear inclusive dates, confirmed zero events, duplicate item/day held, unknown zero affirmation',()=>{
 const x=execute(wear);assert.deepEqual(routes(x),['exact','exact','held','held']);assert.deepEqual(x.results.map(r=>r.distinctWearDays),[2,0,null,null]);assert.deepEqual(x.results.map(r=>r.calculatedClosing),[4,0,null,null]);assert.deepEqual(x.results.map(r=>r.difference),[0,0,null,null]);
});
test('wear signed mismatch, duplicate evidence, dates outside, incomplete affirmation and missing admin',()=>{
 const f=fixture(wear),i=f.items[0],rs=f.wearEvents.slice(0,2);
 for(const wearEvents of [[...rs,rs[0]],[...rs,{...rs[0],eventId:'NEW',evidenceRef:'NEW'}],[{...rs[0],wearDate:'2027-01-19'}],[{...rs[0],recordedLocalDate:'2027-01-19'}],[{...rs[0],itemRevision:'R0'}],[{...rs[0],eventId:null}]])assert.equal(execute(wear,{...f,items:[i],wearEvents}).results[0].route,'held');
 for(const item of [{...i,recordsComplete:false},{...i,itemRowId:null},{...i,zeroEventsAffirmed:true}])assert.equal(execute(wear,{...f,items:[item],wearEvents:rs}).results[0].route,'held');
 let x=execute(wear,{...f,items:[{...i,closingCount:5}],wearEvents:rs});assert.equal(x.results[0].difference,-1);assert.equal(x.results[0].route,'mismatch');
 x=execute(wear,{...f,items:[i],wearEvents:[]});assert.equal(x.results[0].calculatedClosing,null);
 x=execute(wear,{...f,items:[i],wearEvents:[{...rs[0],itemAlias:null}]});assert.equal(x.unclassifiedHeld,1);
});
test('all strict scope effective/cutoff with offset equivalence and malformed envelope',()=>{
 for(const s of slugs){const f=fixture(s);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);assert.throws(()=>execute(s,{...f,scope:{...f.scope,effectiveAt:'2027-02-01T00:00Z'}}),/effectiveAt/);assert.equal(execute(s,{...f,cutoff:'2027-01-31T17:30+05:30'}).cutoff,'2027-01-31T12:00Z');assert.throws(()=>evaluate(read(s).nodes[2].parameters.jsCode,[]),/envelope/);}
});
