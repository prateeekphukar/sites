const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['seed-batch-emergence-observation','seedling-stage-quantity-reconcile','pet-sitter-routine-task-evidence','pet-sitter-supply-handoff-readiness','workshop-consumable-kit-allocation','workshop-kit-component-completeness'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [emergence,stage,task,handoff,allocation,complete]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('emergence latest cumulative, explicit zero, future-only, zero sown and overcount',()=>{
 const x=execute(emergence);assert.deepEqual(routes(x),['recorded_observation','recorded_observation','not_yet_observed','zero_sown_not_assessable','held']);assert.equal(x.results[0].observedCumulative,7);assert.equal(x.results[0].observedEmergencePercent,70);assert.equal(x.results[1].observedEmergencePercent,0);assert.equal(x.results[2].observedEmergencePercent,null);assert.equal(x.results[3].observedEmergencePercent,null);assert.equal(x.viabilityDetermined,false);
});
test('emergence duplicate IDs, decreasing counts and exact UTC tie held',()=>{
 const f=fixture(emergence),r=f.observations[0];let x=execute(emergence,{...f,batches:[f.batches[0]],observations:[r,{...r,observationId:'N',evidenceRef:'N',observedAt:'2027-01-15T09:00Z',cumulativeEmerged:2}]});assert.equal(x.results[0].route,'held');assert.ok(x.results[0].reasons.includes('ambiguous_or_decreasing_cumulative_count'));
 x=execute(emergence,{...f,batches:[f.batches[0]],observations:[r,{...r,observationId:'N',evidenceRef:'N',observedAt:'2027-01-10T14:30+05:30'}]});assert.equal(x.results[0].route,'held');
 x=execute(emergence,{...f,batches:[f.batches[0],f.batches[0]],observations:[r,r]});assert.equal(x.results[0].observedEmergencePercent,null);
});
test('stage balance and explicit loss, mismatch and excess transfer',()=>{
 const x=execute(stage);assert.deepEqual(routes(x),['recorded_stage_match','snapshot_mismatch','held']);assert.deepEqual(x.results[0].derivedCounts,{seedling:5,potted:4,placed:0});assert.equal(x.results[0].recordedLossUnits,1);assert.deepEqual(x.results[1].derivedCounts,{seedling:5,potted:3,placed:0});assert.equal(x.results[2].derivedCounts,null);assert.equal(x.horticulturalAssessment,false);
});
test('stage duplicate transfer, wrong snapshot cutoff, future exclusion, no conflation with loss',()=>{
 const f=fixture(stage),r=f.transfers[0];let x=execute(stage,{...f,cohorts:[f.cohorts[0]],transfers:[r,r],snapshots:[f.snapshots[0]]});assert.equal(x.results[0].route,'held');
 x=execute(stage,{...f,cohorts:[f.cohorts[0]],transfers:[{...r,recordedAt:'2027-02-01T09:00Z'}],snapshots:[{...f.snapshots[0],actualCounts:{seedling:10,potted:0,placed:0}}]});assert.equal(x.results[0].route,'recorded_stage_match');assert.equal(x.results[0].recordedLossUnits,0);assert.deepEqual(x.results[0].excludedFutureIds,['T1']);
 x=execute(stage,{...f,cohorts:[f.cohorts[0]],transfers:[r],snapshots:[{...f.snapshots[0],observedAt:'2027-01-31T12:01Z'}]});assert.equal(x.results[0].route,'held');
});
test('stage same-time transfer and loss with wrong destination invalid',()=>{
 const f=fixture(stage),r=f.transfers[0];let x=execute(stage,{...f,cohorts:[f.cohorts[0]],transfers:[r,{...r,transferId:'N',evidenceRef:'N',kind:'loss',toStage:null,recordedAt:'2027-01-12T14:30+05:30'}],snapshots:[f.snapshots[0]]});assert.ok(x.results[0].reasons.includes('ambiguous_simultaneous_transfer'));
 x=execute(stage,{...f,cohorts:[f.cohorts[0]],transfers:[{...r,kind:'loss'}],snapshots:[f.snapshots[0]]});assert.equal(x.results[0].route,'held');
});
test('task exact occurrence, skipped/missing, exclusive end, future open',()=>{
 const x=execute(task);assert.deepEqual(routes(x),['recorded_done','recorded_skipped','missing_task_evidence','held','window_not_closed']);assert.equal(x.reviewedOccurrenceCount,4);assert.equal(x.recordedDonePercent,25);assert.equal(x.animalHealthAssessed,false);assert.equal(x.contactsMade,0);
});
test('task duplicate evidence, unknown status, nonmedical whitelist and explicit UTC threshold',()=>{
 const f=fixture(task),a=f.tasks[0],l=f.logs[0];let x=execute(task,{...f,tasks:[a],logs:[{...l,recordedAt:'2027-01-25T14:30+05:30'}]});assert.equal(x.results[0].route,'recorded_done');
 x=execute(task,{...f,tasks:[a],logs:[l,l]});assert.equal(x.results[0].route,'held');
 x=execute(task,{...f,tasks:[a],logs:[{...l,status:'unknown'}]});assert.equal(x.results[0].route,'recorded_unknown');
 x=execute(task,{...f,tasks:[{...a,category:'other_uncategorized'}],logs:[l]});assert.equal(x.results[0].route,'held');
 assert.equal(execute(task,{...f,tasks:[f.tasks[4]],logs:[]}).recordedDonePercent,null);
});
test('handoff exact available-through, shortage, missing, unit mismatch and expiry',()=>{
 const x=execute(handoff);assert.deepEqual(routes(x),['recorded_quantity_ready','recorded_shortage','missing_handoff_evidence','held','held']);assert.equal(x.results[0].availableQty,5);assert.equal(x.results[1].shortageQty,1);assert.equal(x.results[3].availableQty,null);assert.equal(x.careSafetyCertified,false);assert.equal(x.purchasesMade,0);
});
test('handoff zero availability shortage vs missing, duplicate and unconfirmed hold',()=>{
 const f=fixture(handoff),n=f.needs[0],s=f.stored[0];let x=execute(handoff,{...f,needs:[n],stored:[{...s,availableQty:0}]});assert.equal(x.results[0].shortageQty,5);assert.equal(x.results[0].route,'recorded_shortage');
 x=execute(handoff,{...f,needs:[n],stored:[s,s]});assert.equal(x.results[0].route,'held');
 x=execute(handoff,{...f,needs:[n],stored:[{...s,status:'unknown'}]});assert.equal(x.results[0].availableQty,null);
});
test('allocation independent seat, spare and shared unit arithmetic, existing reservations and pending plans',()=>{
 const x=execute(allocation),m=Object.fromEntries(x.results.map(r=>[r.materialKey,r]));assert.deepEqual([m.PAPER.requiredQty,m.PAPER.optionalQty,m.PAPER.availableQty,m.PAPER.shortageQty,m.PAPER.optionalShortfall],[10,4,11,0,3]);assert.equal(m.STICKERS.shortageQty,1);assert.equal(m.CARDS.route,'recorded_allocation_match');assert.equal(x.ordersPlaced,0);
});
test('allocation zero stock real shortage, mismatched unit and unresolved duplicate plan hold',()=>{
 const f=fixture(allocation),s=f.stock;let x=execute(allocation,{...f,stock:[{...s[0],onHandQty:0,otherCommittedQty:0},s[1],s[2]]});assert.equal(x.results.find(r=>r.materialKey==='PAPER').shortageQty,10);
 x=execute(allocation,{...f,stock:[{...s[0],unit:'pack'},s[1],s[2]]});assert.equal(x.results.find(r=>r.materialKey==='PAPER').route,'held');
 x=execute(allocation,{...f,plans:[...f.plans,f.plans[0]]});assert.ok(x.results.every(r=>r.route==='held'));
});
test('allocation missing BOM, duplicate material rows, negative free stock prevent false match',()=>{
 const f=fixture(allocation);let x=execute(allocation,{...f,plans:[{...f.plans[0],projectVersion:'MISSING'}]});assert.ok(x.results.every(r=>r.route==='held'));assert.ok(x.issues.some(i=>i.reason==='missing_project_bom'));
 x=execute(allocation,{...f,components:[...f.components,f.components[0]]});assert.ok(x.results.every(r=>r.route==='held'));
 x=execute(allocation,{...f,stock:[{...f.stock[0],onHandQty:0,otherCommittedQty:1},...f.stock.slice(1)]});assert.equal(x.results.find(r=>r.materialKey==='PAPER').route,'held');
});
test('kit exact, short/missing/unexpected, wrong version and empty BOM',()=>{
 const x=execute(complete);assert.deepEqual(routes(x),['recorded_all_components_match','component_exception','held','held']);const d=Object.fromEntries(x.results[1].details.map(r=>[r.materialKey,r.route]));assert.deepEqual(d,{PAPER:'quantity_short',CARD:'missing_component',EXTRA:'unexpected_component'});assert.equal(x.recordedCompletePercent,25);assert.equal(x.distributedKits,0);assert.equal(x.actualPackingVerified,false);
});
test('kit duplicate component records never assume sum, duplicate IDs, wrong units and undefined denominator',()=>{
 const f=fixture(complete),k=f.kits[0],p=f.packed.slice(0,2);let x=execute(complete,{...f,kits:[k],packed:[...p,{...p[0],packRecordId:'N',evidenceRef:'N'}]});assert.ok(x.results[0].details.some(r=>r.route==='duplicate_component'));assert.equal(x.results[0].route,'component_exception');
 x=execute(complete,{...f,kits:[k],packed:[...p,p[0]]});assert.equal(x.results[0].route,'held');
 x=execute(complete,{...f,kits:[k],packed:[{...p[0],unit:'pack'},p[1]]});assert.ok(x.results[0].details.some(r=>r.route==='unit_mismatch'));
 assert.equal(execute(complete,{...f,kits:[],packed:[]}).recordedCompletePercent,null);
 assert.equal(execute(complete,{...f,kits:[k,{}],packed:p}).recordedCompletePercent,null);
});
test('all six reject malformed envelope, invalid cutoff timezone and oversize arrays',()=>{
 for(const s of slugs){const f=fixture(s),code=read(s).nodes[2].parameters.jsCode;assert.throws(()=>evaluate(code,[]),/one JSON envelope/);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);const arr=Object.keys(f).find(k=>Array.isArray(f[k]));assert.throws(()=>execute(s,{...f,[arr]:Array(10001).fill({})}),/10000/);}
});
test('cross-cohort transfer held, zero confirmed kits does not masquerade as allocation match',()=>{
 const f=fixture(stage),r=f.transfers[0];let x=execute(stage,{...f,cohorts:[f.cohorts[0]],transfers:[{...r,fromCohortId:'C1',toCohortId:'C2'}],snapshots:[f.snapshots[0]]});assert.equal(x.results[0].route,'held');
 const a=fixture(allocation);x=execute(allocation,{...a,plans:[{...a.plans[0],seatCount:0,spareKits:0}]});assert.ok(x.results.every(r=>r.route==='no_confirmed_demand'));
});
