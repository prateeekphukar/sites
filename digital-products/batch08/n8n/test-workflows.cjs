"use strict";
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=["appointment-attendance-outcome-audit","cancelled-slot-waitlist-match","appointment-buffer-conflict-check","appointment-reschedule-state-reconcile","service-session-credit-reconcile","appointment-confirmation-evidence-gate"];
const load=slug=>JSON.parse(fs.readFileSync(path.join(__dirname,slug,'workflow.json'),'utf8'));
function run(code,items){
 const result=vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>JSON.parse(JSON.stringify(items))}},{timeout:3000});
 return JSON.parse(JSON.stringify(result));
}
function fixture(slug){const w=load(slug);return run(w.nodes[1].parameters.jsCode,[{json:{}}])[0].json;}
function execute(slug,cfg=fixture(slug)){
 const w=load(slug),out=run(w.nodes[2].parameters.jsCode,[{json:cfg}]);
 assert.equal(out.length,1);assert.equal(typeof out[0].json,'object');return out[0].json;
}
for(const slug of slugs){
 test('valid guarded workflow topology: '+slug,()=>{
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
  assert.ok(!/https?:\/\//.test(w.nodes[2].parameters.jsCode));assert.equal(fixture(slug).rows.length>0,true);
 });
}
test('attendance recorded denominator and actual minutes; cancellations and future separate',()=>{const x=execute('appointment-attendance-outcome-audit');assert.deepEqual(x.totals,{completed:2,no_show:1,cancelled:1,actualMinutes:120});assert.equal(x.attendanceDenominator,3);assert.equal(x.noShowPercent,33.33);assert.equal(x.averageCompletedMinutes,60);assert.equal(x.held.length,1);assert.equal(x.revenueInferred,false);});
test('attendance rejects duplicate and missing actual; handles explicit timezone offsets',()=>{const f=fixture('appointment-attendance-outcome-audit'),r=f.rows[0];let x=execute('appointment-attendance-outcome-audit',{...f,rows:[r,r,{...r,bookingId:'B9',actualEnd:null}]});assert.equal(x.held.length,3);assert.equal(x.noShowPercent,null);x=execute('appointment-attendance-outcome-audit',{...f,rows:[{...r,actualStart:'2027-01-15T14:35+05:30',actualEnd:'2027-01-15T15:25+05:30'}]});assert.equal(x.totals.actualMinutes,50);});
test('cancelled slot only matches opted-in duration/provider/service and no communication',()=>{const x=execute('cancelled-slot-waitlist-match');assert.deepEqual(x.matches,[{slotId:'S1',candidates:[{waitId:'W1',candidateStart:'2027-01-15T10:20Z',candidateEnd:'2027-01-15T10:50Z'}]}]);assert.equal(x.heldSlots.length,1);assert.equal(x.notOptedIn.length,1);assert.equal(x.booked+x.messagesSent,0);});
test('waitlist duplicate ID and malformed non-explicit timestamp held; exact boundary fits',()=>{const f=fixture('cancelled-slot-waitlist-match'),r=f.rows[0];let x=execute('cancelled-slot-waitlist-match',{...f,rows:[r,r,{...r,waitId:'BAD',earliest:'2027-01-15T10:20'}]});assert.equal(x.held.length,3);assert.equal(x.matches[0].candidates.length,0);x=execute('cancelled-slot-waitlist-match',{...f,rows:[{...f.rows[3],durationMinutes:20}]});assert.equal(x.matches[0].candidates[0].candidateEnd,'2027-01-15T11:00Z');});
test('buffer conflict fixture UTC conversion, provider/resource and touching ends',()=>{const x=execute('appointment-buffer-conflict-check');assert.deepEqual(x.intervals[0],{bookingId:'B1',bufferedStart:'2027-01-15T03:20Z',bufferedEnd:'2027-01-15T04:45Z'});assert.deepEqual(x.conflicts.map(c=>c.shared),[['provider'],['resource']]);assert.equal(x.excluded.length,1);assert.equal(x.availabilityVerified,false);});
test('buffer invalid offset, impossible date and duplicate IDs held',()=>{const f=fixture('appointment-buffer-conflict-check'),r=f.rows[0],x=execute('appointment-buffer-conflict-check',{...f,rows:[r,r,{...r,bookingId:'BAD',start:'2027-01-15T09:00+15:00'},{...r,bookingId:'BAD2',start:'2027-02-30T09:00Z'}]});assert.equal(x.held.length,4);assert.equal(x.conflicts.length,0);});
test('reschedule exactly one recorded active, pending and stale held',()=>{const x=execute('appointment-reschedule-state-reconcile');assert.deepEqual(x.results.map(r=>r.route),['replacement_recorded_active','held','held','old_recorded_active','held']);assert.equal(x.results[0].recordedActiveId,'NEW1');assert.ok(x.results[1].reasons.includes('expected_exactly_one_active_booking'));assert.ok(x.results[2].reasons.includes('pending_or_invalid_state'));assert.equal(x.changesMade,0);});
test('reschedule duplicate booking snapshots, shared pairs, wrong linkage held',()=>{const f=fixture('appointment-reschedule-state-reconcile');let x=execute('appointment-reschedule-state-reconcile',{...f,bookings:[...f.bookings,f.bookings[0]],rows:[f.rows[0]]});assert.ok(x.results[0].reasons.includes('missing_or_ambiguous_booking_record'));x=execute('appointment-reschedule-state-reconcile',{...f,rows:[f.rows[0],{...f.rows[0],requestId:'NEW'}]});assert.ok(x.results.every(r=>r.reasons.includes('booking_referenced_by_multiple_pairs')));x=execute('appointment-reschedule-state-reconcile',{...f,bookings:f.bookings.map(b=>b.id==='NEW1'?{...b,replacesId:'OTHER'}:b),rows:[f.rows[0]]});assert.ok(x.results[0].reasons.includes('linkage_mismatch'));});
test('session allowance exact completed distinct units, pending/voided excluded, overage/missing evidence held',()=>{const x=execute('service-session-credit-reconcile');assert.deepEqual(x.rollup.map(p=>[p.packageId,p.completedUnits,p.remainingBasedOnValidRecords,p.route]),[['PK1',3,2,'review_recorded_balance'],['PK2',3,-1,'overage_hold'],['PK3',0,4,'incomplete_hold']]);assert.equal(x.rollup[0].pendingRows,1);assert.equal(x.rollup[0].voidedRows,1);assert.equal(x.creditsChanged+x.paymentsInitiated,0);});
test('duplicate session, unknown package, service and negative units do not count',()=>{const f=fixture('service-session-credit-reconcile'),r=f.rows[0],x=execute('service-session-credit-reconcile',{...f,rows:[r,r,{...r,sessionId:'U',packageId:'UNKNOWN'},{...r,sessionId:'M',service:'other',units:-1}]});assert.equal(x.held.length,4);assert.equal(x.rollup[0].completedUnits,0);assert.equal(x.rollup[0].route,'incomplete_hold');});
test('confirmation current booking slot/version, allowed channel and reference; zero send',()=>{const x=execute('appointment-confirmation-evidence-gate');assert.equal(x.matched,1);assert.deepEqual(x.results[1].reasons,['slot_mismatch','version_mismatch','channel_not_listed']);assert.ok(x.results[2].reasons.includes('booking_not_active'));assert.ok(x.results[3].reasons.includes('confirmation_reference_missing'));assert.ok(x.results[3].reasons.includes('invalid_or_future_recorded_at'));assert.equal(x.confirmationsSent+x.appointmentsChanged,0);});
test('confirmation ambiguous bookings and duplicate evidence held',()=>{const f=fixture('appointment-confirmation-evidence-gate'),r=f.rows[0],x=execute('appointment-confirmation-evidence-gate',{...f,bookings:[...f.bookings,f.bookings[0]],rows:[r,r]});assert.equal(x.matched,0);assert.ok(x.results.every(r=>r.reasons.includes('missing_or_ambiguous_booking')&&r.reasons.includes('duplicate_confirmation_id')));});
test('all six reject malformed envelope and over-cap rows',()=>{for(const slug of slugs){assert.throws(()=>execute(slug,{rows:{}}));assert.throws(()=>execute(slug,{rows:Array(10001).fill({})}));}});
