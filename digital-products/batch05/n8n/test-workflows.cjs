"use strict";
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=["purchase-request-routing","supplier-performance-rollup","sop-evidence-checklist","return-case-review","packaging-dimensional-review"];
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
test('purchase fixture routes threshold inclusively and holds invalids',()=>{const x=execute('purchase-request-routing');assert.deepEqual(x.routes.map(r=>[r.id,r.totalMinor,r.draftRoute]),[['P1',50000,'standard_review'],['P2',100000,'enhanced_review']]);assert.deepEqual(x.held.map(h=>h.row),[3,4]);assert.equal(x.approved+x.purchased,0);});
test('purchase false quantity, duplicate ID, invalid threshold held or rejected',()=>{const f=fixture('purchase-request-routing'),r=f.rows[0],x=execute('purchase-request-routing',{...f,rows:[{...r,quantity:0},r]});assert.equal(x.held.length,2);assert.ok(x.held[0].reasons.includes('invalid_quantity'));assert.throws(()=>execute('purchase-request-routing',{...f,thresholdMinor:0}));});
test('supplier fixture rollup denominators and invalid defects',()=>{const x=execute('supplier-performance-rollup');assert.equal(x.used,4);assert.deepEqual(x.rollup.map(v=>[v.supplier,v.shipmentCount,v.completed,v.open,v.onTimePercent,v.defectPercent]),[['DEMO-A',3,2,1,50,3.33],['DEMO-B',1,1,0,100,0]]);assert.ok(x.held[0].reasons.includes('inconsistent_quantities'));});
test('supplier open shipment null denominator and duplicate rejection',()=>{const f=fixture('supplier-performance-rollup');let r=f.rows[2];let x=execute('supplier-performance-rollup',{rows:[r]});assert.equal(x.rollup[0].onTimePercent,null);assert.equal(x.rollup[0].defectPercent,null);x=execute('supplier-performance-rollup',{rows:[r,r]});assert.equal(x.held.length,2);assert.equal(x.rollup.length,0);});
test('SOP fixture reports gaps without reference or certification',()=>{const x=execute('sop-evidence-checklist');assert.equal(x.pairsChecked,4);assert.equal(x.complete.length,1);assert.deepEqual(x.gaps.map(g=>g.reason),['not_verified','expired_reference','missing_record']);assert.ok(!JSON.stringify(x).includes('Synthetic ref'));assert.equal(x.certificationsIssued,0);});
test('SOP inclusive expiry and duplicate ambiguity',()=>{const f=fixture('sop-evidence-checklist');const r={...f.rows[0],validThrough:f.asOf};let x=execute('sop-evidence-checklist',{...f,rows:[r]});assert.equal(x.complete.length,1);x=execute('sop-evidence-checklist',{...f,rows:[r,r]});assert.equal(x.complete.length,0);assert.equal(x.gaps[0].reason,'ambiguous_duplicate_records');assert.throws(()=>execute('sop-evidence-checklist',{...f,people:['D','D']}));});
test('return fixture exact policy-day boundary, manual review, no refunds',()=>{const x=execute('return-case-review');assert.equal(x.matched,1);assert.equal(x.results[0].daysSincePurchase,30);assert.equal(x.manualReview,4);assert.deepEqual(x.results.slice(1).map(r=>r.issues[0]),['outside_supplied_window','category_not_listed','condition_not_listed','invalid_date_sequence']);assert.equal(x.refundsInitiated+x.decisionsMade,0);});
test('return duplicate, future request and invalid policy',()=>{const f=fixture('return-case-review'),r={...f.rows[0],requestDate:'2027-02-02'};const x=execute('return-case-review',{...f,rows:[r,r]});assert.equal(x.manualReview,2);assert.ok(x.results.every(c=>c.issues.includes('duplicate_case_id')&&c.issues.includes('invalid_date_sequence')));assert.throws(()=>execute('return-case-review',{...f,policy:{...f.policy,windowDays:-1}}));});
test('package fixture rotation and dimensional mismatch',()=>{const x=execute('packaging-dimensional-review');assert.equal(x.within,1);assert.equal(x.mismatch,1);assert.deepEqual(x.results[0].deltaMm,[0,1,0]);assert.deepEqual(x.results[1].deltaMm,[5,0,0]);assert.equal(x.held.length,2);assert.equal(x.changesMade,0);});
test('package orientation, tolerance equality and invalid units',()=>{const f=fixture('packaging-dimensional-review');let x=execute('packaging-dimensional-review',{...f,allowRotation:false,rows:[f.rows[0]]});assert.equal(x.mismatch,1);x=execute('packaging-dimensional-review',{...f,rows:[{...f.rows[0],measured:[102,80,40]}]});assert.equal(x.within,1);x=execute('packaging-dimensional-review',{...f,rows:[{...f.rows[0],measured:[100.1,80,40]}]});assert.equal(x.held.length,1);});
test('all five reject malformed envelopes and over-cap arrays',()=>{for(const slug of slugs){assert.throws(()=>execute(slug,{rows:{}}));assert.throws(()=>execute(slug,{rows:Array(10001).fill({})}));}});
