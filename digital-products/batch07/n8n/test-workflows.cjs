"use strict";
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=["warranty-evidence-readiness","pantry-use-first-review","assignment-deadline-capacity-check","assignment-submission-evidence-check","asset-usage-scope-review","asset-attribution-completeness"];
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
test('warranty fixture matches only aligned evidence, no claims filed',()=>{const x=execute('warranty-evidence-readiness');assert.equal(x.ready,1);assert.ok(x.results[1].reasons.includes('receipt_reference_mismatch'));assert.ok(x.results[2].reasons.includes('purchase_record_missing'));assert.ok(x.results[2].reasons.includes('invalid_date_sequence'));assert.equal(x.claimsFiled+x.eligibilityDecided,0);});
test('warranty duplicate purchase and item/date mismatch',()=>{const f=fixture('warranty-evidence-readiness');let x=execute('warranty-evidence-readiness',{...f,purchases:[f.purchases[0],f.purchases[0]],rows:[f.rows[0]]});assert.ok(x.results[0].reasons.includes('ambiguous_purchase_id'));x=execute('warranty-evidence-readiness',{...f,rows:[{...f.rows[0],itemId:'OTHER',purchaseDate:'2026-10-03'}]});assert.ok(x.results[0].reasons.includes('item_mismatch'));assert.ok(x.results[0].reasons.includes('purchase_date_mismatch'));});
test('pantry sorts label reviews, separates unknown/later/empty/invalid',()=>{const x=execute('pantry-use-first-review');assert.deepEqual(x.queue.map(r=>r.id),['A','B']);assert.deepEqual(x.later.map(r=>r.id),['C']);assert.equal(x.unknown[0].id,'D');assert.equal(x.emptyRows[0].id,'E');assert.ok(x.invalid[0].reasons.includes('invalid_label_date'));});
test('pantry duplicate, invalid quantity and exact window boundary',()=>{const f=fixture('pantry-use-first-review'),r={...f.rows[1],labelDate:'2027-01-22'};let x=execute('pantry-use-first-review',{...f,rows:[r]});assert.equal(x.queue.length,1);x=execute('pantry-use-first-review',{...f,rows:[{...r,quantity:-1},r]});assert.equal(x.invalid.length,2);assert.ok(x.invalid[0].reasons.includes('invalid_quantity'));});
test('capacity fixture excludes both overlapping slots, cumulative same-deadline effort',()=>{const x=execute('assignment-deadline-capacity-check');assert.deepEqual(x.excludedSlots.map(s=>s.id),['S1','S2']);assert.deepEqual(x.checkpoints.map(c=>[c.cumulativeKnownRemainingMinutes,c.usableMinutes,c.shortfallMinutes,c.slackMinutes]),[[150,120,30,0],[210,240,0,30]]);});
test('capacity clips past slot time, touching intervals, invalid timestamps and duplicate IDs',()=>{const f=fixture('assignment-deadline-capacity-check');const x=execute('assignment-deadline-capacity-check',{...f,slots:[{id:'S1',start:'2027-01-15T08:00Z',end:'2027-01-15T10:00Z'},{id:'S2',start:'2027-01-15T10:00Z',end:'2027-01-15T11:00Z'},{id:'BAD',start:'2027-01-15T08:00+05:30',end:'2027-01-15T09:00Z'}],rows:[{id:'A',due:'2027-01-15T10:30Z',remainingMinutes:90},{id:'B',due:'2027-01-15T10:30Z',remainingMinutes:20},{id:'B',due:'2027-01-15T10:30Z',remainingMinutes:20}]});assert.equal(x.excludedSlots.length,1);assert.equal(x.held.length,2);assert.equal(x.checkpoints[0].usableMinutes,90);assert.equal(x.checkpoints[0].shortfallMinutes,0);assert.throws(()=>execute('assignment-deadline-capacity-check',{...f,asOf:'2027-02-30T09:00Z'}));});
test('submission fixture version, rubric, attachments and receipt checks',()=>{const x=execute('assignment-submission-evidence-check');assert.equal(x.evidenceReady,1);assert.ok(x.results[1].issues.includes('submission_version_mismatch'));assert.ok(x.results[1].issues.includes('rubric_missing:R2'));assert.ok(x.results[1].issues.includes('attachment_missing:PDF'));assert.ok(x.results[1].issues.includes('receipt_reference_missing'));assert.ok(x.results[2].issues.includes('receipt_assignment_or_version_mismatch'));assert.equal(x.submitted+x.gradesAssigned,0);});
test('submission duplicate rubric and future receipt held',()=>{const f=fixture('assignment-submission-evidence-check'),r=f.rows[0],x=execute('assignment-submission-evidence-check',{...f,rows:[{...r,rubricRefs:[...r.rubricRefs,r.rubricRefs[0]],receipt:{...r.receipt,receivedUtc:'2027-01-16T00:00Z'}}]});assert.ok(x.results[0].issues.includes('rubric_duplicate:R1'));assert.ok(x.results[0].issues.includes('invalid_or_future_receipt_time'));});
test('asset scope inclusive end, stale, withdrawn, conflicts and missing records',()=>{const x=execute('asset-usage-scope-review');assert.equal(x.matched,1);assert.deepEqual(x.results[1].reasons,['version_mismatch','channel_not_listed','date_outside_recorded_range']);assert.ok(x.results[2].reasons.includes('record_not_current'));assert.ok(x.results[3].reasons.includes('conflicting_or_duplicate_permission_records'));assert.ok(x.results[4].reasons.includes('permission_record_missing'));assert.equal(x.authorizationsGranted+x.published,0);});
test('asset scope invalid range and duplicate planned usage held',()=>{const f=fixture('asset-usage-scope-review'),r=f.rows[0],x=execute('asset-usage-scope-review',{...f,permissions:[{...f.permissions[0],validFrom:'2027-02-01'}],rows:[r,r]});assert.equal(x.matched,0);assert.ok(x.results[0].reasons.includes('invalid_permission_scope_record'));assert.ok(x.results[1].reasons.includes('duplicate_usage_id'));});
test('attribution fixture completeness, wrong format, missing creator, duplicate and missing record',()=>{const x=execute('asset-attribution-completeness');assert.equal(x.complete,1);assert.deepEqual(x.results[1].issues,['credit_format_mismatch','missing_or_invalid_creator']);assert.deepEqual(x.results[2].issues,['ambiguous_or_duplicate_credit_records']);assert.deepEqual(x.results[3].issues,['credit_record_missing']);assert.ok(!JSON.stringify(x).includes('Synthetic Creator'));assert.equal(x.attributionTextGenerated+x.rightsVerified,0);});
test('attribution version mismatch, unmapped rows and duplicate planned IDs',()=>{const f=fixture('asset-attribution-completeness'),r=f.rows[0],x=execute('asset-attribution-completeness',{...f,rows:[{...r,version:'OLDER'},{...r,usageId:'UNKNOWN'}]});assert.equal(x.complete,0);assert.ok(x.results[0].issues.includes('version_mismatch'));assert.equal(x.unmapped.length,1);assert.throws(()=>execute('asset-attribution-completeness',{...f,planned:[f.planned[0],f.planned[0]]}));});
test('all six reject malformed envelopes and over-cap rows',()=>{for(const slug of slugs){assert.throws(()=>execute(slug,{rows:{}}));assert.throws(()=>execute(slug,{rows:Array(10001).fill({})}));}});
