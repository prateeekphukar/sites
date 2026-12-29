"use strict";
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['move-box-arrival-manifest-reconcile','move-item-condition-evidence-pair','shared-home-essentials-assignment-conflict','shared-gear-loan-capacity-check','gear-return-inspection-clearance','utility-meter-reading-discrepancy'];
const load=slug=>JSON.parse(fs.readFileSync(path.join(__dirname,slug,'workflow.json'),'utf8'));
function run(code,items){
 const result=vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>JSON.parse(JSON.stringify(items))}},{timeout:3000});
 return JSON.parse(JSON.stringify(result));
}
function fixture(slug){return run(load(slug).nodes[1].parameters.jsCode,[{json:{}}])[0].json;}
function execute(slug,cfg=fixture(slug)){
 const out=run(load(slug).nodes[2].parameters.jsCode,[{json:cfg}]);
 assert.equal(out.length,1);assert.equal(typeof out[0].json,'object');return out[0].json;
}
for(const slug of slugs)test('valid inactive topology and fixture: '+slug,()=>{
 const w=load(slug);
 assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(w.settings.executionOrder,'v1');
 assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.equal(new Set(w.nodes.map(n=>n.name)).size,3);
 assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);
 for(const [i,n] of w.nodes.entries()){
  assert.equal(n.position.length,2);assert.ok(!n.credentials);assert.ok(!n.disabled);
  if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(n.parameters.jsCode);}
  if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);
 }
 assert.equal(Object.keys(w.connections).length,2);assert.ok(!w.connections[w.nodes[2].name]);
 assert.ok(!/https?:\/\//.test(w.nodes[2].parameters.jsCode));assert.ok(fixture(slug).rows.length);
});
const [manifest,pair,home,gear,ret,meter]=slugs;
const routes=x=>x.results.map(r=>r.route);
test('manifest independently known five routes and no physical proof',()=>{
 const x=execute(manifest);assert.deepEqual(routes(x),['recorded_match','wrong_room','missing_arrival_record','held','unexpected_arrival']);
 assert.deepEqual(x.totals,{recorded_match:1,wrong_room:1,missing_arrival_record:1,unexpected_arrival:1,held:1});assert.equal(x.physicalArrivalVerified,false);assert.equal(x.reviewRequired,true);
});
test('manifest repeated references hold both, missing ID flagged, known exact match remains explicit',()=>{
 const f=fixture(manifest),x=execute(manifest,{...f,rows:[{...f.rows[0],dispatchRef:'D2'},f.rows[1]],arrivals:[...f.arrivals.slice(0,2),{arrivalRef:'ORPHAN'}]});
 assert.deepEqual(routes(x),['held','held']);assert.ok(x.results.every(r=>r.reasons.includes('invalid_dispatch_evidence')));assert.equal(x.unlinked.length,1);
 const z=execute(manifest,{rows:[f.rows[0]],arrivals:[f.arrivals[0]]});assert.equal(z.reviewRequired,false);assert.equal(z.physicalArrivalVerified,false);
});
test('condition pair coverage, changed status and reversed timestamp',()=>{
 const x=execute(pair);assert.deepEqual(routes(x),['recorded_unchanged','recorded_condition_changed','held','held']);assert.equal(x.paired,2);assert.equal(x.changed,1);assert.equal(x.pairCoveragePercent,50);assert.ok(x.results[3].reasons.includes('before_not_earlier_than_after'));assert.equal(x.liabilityDetermined,false);
});
test('condition same UTC instant invalid order; repeated refs across items poison both; no denominator null',()=>{
 const f=fixture(pair),x=execute(pair,{...f,rows:[f.rows[0],{...f.rows[1],recordedAt:'2027-01-05T14:30+05:30'}, {...f.rows[2],evidenceRef:'P1'},f.rows[3]]});
 assert.deepEqual(routes(x),['held','held']);assert.ok(x.results.every(r=>r.reasons.includes('invalid_or_ambiguous_evidence')));assert.equal(execute(pair,{...f,rows:[]}).pairCoveragePercent,null);
});
test('home assignments flag duplicate commitments and quantity mismatch, personal excluded',()=>{
 const x=execute(home);assert.deepEqual(routes(x),['recorded_assignment_match','multiple_commitments_review','unassigned','personal_excluded','quantity_mismatch']);assert.equal(x.results[1].committedUnits,2);assert.ok(x.results[1].reasons.includes('quantity_mismatch'));assert.equal(x.purchasesMade+x.paymentsInitiated,0);
});
test('home missing owners, duplicate commitment IDs and unknown items held',()=>{
 const f=fixture(home),r=f.commitments[0],x=execute(home,{rows:f.rows.slice(0,2),commitments:[r,{...r,itemId:'K2',ownerAlias:''},{...r,commitmentId:'ORPHAN',itemId:'K9'}]});
 assert.ok(x.results.every(v=>v.route==='held'));assert.equal(x.results[0].committedUnits,null);assert.ok(x.results[1].reasons.includes('invalid_or_duplicate_commitment'));
});
test('home cancelled commitment excluded; active split commitments review even if exact sum',()=>{
 const f=fixture(home),r=f.commitments[0],x=execute(home,{rows:[f.rows[0]],commitments:[{...r,units:1},{...r,commitmentId:'C8',ownerAlias:'H2',units:1},{...r,commitmentId:'C9',status:'cancelled',units:5}]});assert.equal(x.results[0].committedUnits,2);assert.equal(x.results[0].route,'multiple_commitments_review');assert.equal(x.results[0].reasons.length,0);
});
test('gear confirmed quantity peak and half-open handoff with exact deficit',()=>{
 const x=execute(gear);assert.deepEqual(x.results.map(r=>[r.poolId,r.peakValidatedConfirmedUnits,r.route]),[['CAM',4,'capacity_conflict'],['AUDIO',1,'recorded_confirmed_within_capacity']]);assert.deepEqual(x.results[0].conflicts,[{start:'2027-01-10T10:00Z',end:'2027-01-10T11:00Z',units:4,deficit:1}]);assert.equal(x.results[0].excluded[0].status,'pending');assert.equal(x.bookingsMade,0);
});
test('gear offset equivalent and touching intervals, zero capacity not false safe',()=>{
 const f=fixture(gear),r=f.rows[0],x=execute(gear,{pools:[{poolId:'CAM',usableUnits:2}],rows:[r,{...r,loanId:'L9',start:'2027-01-10T16:30+05:30',end:'2027-01-10T17:30+05:30'}]});assert.equal(x.results[0].peakValidatedConfirmedUnits,2);assert.equal(x.results[0].route,'recorded_confirmed_within_capacity');
 const z=execute(gear,{pools:[{poolId:'CAM',usableUnits:0}],rows:[r]});assert.equal(z.results[0].capacityDeficitLowerBound,2);
});
test('gear duplicate cross-pool loans, impossible dates, unknown pool hold; unlinked hold all',()=>{
 const f=fixture(gear),r=f.rows[0],x=execute(gear,{pools:f.pools,rows:[r,{...r,poolId:'AUDIO'},{...r,loanId:'BAD',start:'2027-02-30T09:00Z'},{...r,loanId:'U',poolId:'GHOST'},{loanId:'ORPHAN'}]});
 assert.ok(x.results.every(v=>v.route==='incomplete_hold'));assert.equal(x.results[0].held.length,2);assert.equal(x.results[2].usableUnits,null);assert.equal(x.unlinked.length,1);
});
test('return fixture quantity, damage, missing and stale inspection block loan clearance',()=>{
 const x=execute(ret);assert.deepEqual(routes(x),['recorded_clearance_evidence_complete','held','held','held','held']);assert.ok(x.loans.every(l=>l.route==='hold_loan'));assert.ok(x.results[1].reasons.includes('return_quantity_not_matched'));assert.ok(x.results[2].reasons.includes('condition_not_recorded_intact'));assert.ok(x.results[3].reasons.includes('missing_or_duplicate_inspection'));assert.ok(x.results[4].reasons.includes('inspection_not_current_complete_ready'));assert.equal(x.physicalSafetyCertified,false);
});
test('return valid multi-part complete, duplicate returns and unrelated unlinked evidence hold',()=>{
 const f=fixture(ret),r=f.returns[0],x=execute(ret,{...f,rows:f.rows.slice(0,2),returns:[r,f.returns[1],{...f.returns[1],returnId:'NEW',returnedAt:'2027-01-12T09:30Z'}],inspections:[f.inspections[0],{...f.inspections[1],inspectedUnits:2}]});
 assert.equal(x.loans[0].route,'all_recorded_components_clear');assert.equal(x.inventoryChanged,false);
 const z=execute(ret,{...f,rows:[f.rows[0]],returns:[r,r,{}],inspections:[f.inspections[0]]});assert.equal(z.results[0].returnedUnits,null);assert.ok(z.results[0].reasons.includes('invalid_or_duplicate_return'));assert.ok(z.results[0].reasons.includes('unlinked_evidence_requires_review'));
});
test('meter expected discrepancy, within tolerance, reset and estimated held',()=>{
 const x=execute(meter);assert.deepEqual(routes(x),['discrepancy_review','within_recorded_tolerance','held','held']);assert.equal(x.results[0].observedUsage,100);assert.equal(x.results[0].delta,10);assert.ok(Math.abs(x.results[1].delta-0.4)<1e-10);assert.ok(x.results[2].reasons.includes('negative_change_possible_reset_or_rollover'));assert.ok(x.results[3].reasons.includes('invalid_duplicate_or_nonactual_boundary'));assert.equal(x.billOrTariffDetermined,false);
});
test('meter exact period, duplicate reading ID and matching unit enforced; no mixing',()=>{
 const f=fixture(meter),r=f.readings[0],x=execute(meter,{...f,rows:f.rows.slice(0,2),readings:[r,{...f.readings[1],unit:'m3'}, {...f.readings[2],readingId:'R1'},f.readings[3]]});
 assert.deepEqual(routes(x),['held','held']);assert.ok(x.results[0].reasons.includes('missing_or_duplicate_exact_boundary'));assert.ok(x.results[1].reasons.includes('invalid_duplicate_or_nonactual_boundary'));
});
test('meter exact threshold with offset conversion, same boundary duplicate held, real zero usage',()=>{
 const f=fixture(meter),r=f.rows[0],b=f.readings[0],e=f.readings[1],x=execute(meter,{...f,rows:[{...r,start:'2027-01-01T05:30+05:30',reportedUsage:99.5}],readings:[b,e]});
 assert.equal(x.results[0].route,'within_recorded_tolerance');
 const z=execute(meter,{...f,rows:[{...r,reportedUsage:0}],readings:[b,{...e,value:b.value}]});assert.equal(z.results[0].observedUsage,0);assert.equal(z.results[0].delta,0);assert.equal(z.results[0].route,'within_recorded_tolerance');
 const d=execute(meter,{...f,rows:[r],readings:[b,e,{...e,readingId:'DUP'}]});assert.equal(d.results[0].route,'held');
});
test('all six reject malformed envelope or oversize rows',()=>{for(const slug of slugs){assert.throws(()=>execute(slug,{rows:{}}));assert.throws(()=>execute(slug,{rows:Array(10001).fill({})}));assert.throws(()=>run(load(slug).nodes[2].parameters.jsCode,[]));}});
