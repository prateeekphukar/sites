"use strict";
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=["receipt-normalization","stale-task-queue","record-quality-gate","intake-payload-validation","catalog-duplicate-review"];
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
test('receipt defaults exact minor units, duplicate held',()=>{const x=execute('receipt-normalization');assert.deepEqual(x.counts,{accepted:3,held:3});assert.deepEqual(x.totalsMinor,{USD:1950,INR:12000});assert.deepEqual(x.held[0].reasons,['invalid_amount']);assert.ok(x.held.slice(1).every(r=>r.reasons.includes('duplicate_id')));});
test('receipt invalid date and unsupported currency held',()=>{const x=execute('receipt-normalization',{rows:[{id:'r',date:'2027-02-30',currency:'JPY',amount:'0',category:'test'}]});assert.equal(x.counts.held,1);assert.deepEqual(x.held[0].reasons,['invalid_date','unsupported_currency','invalid_amount']);});
test('stale defaults priority ordering, future date rejected',()=>{const x=execute('stale-task-queue');assert.deepEqual(x.queue.map(r=>r.id),['T2','T1']);assert.equal(x.fresh,1);assert.equal(x.excludedDone,1);assert.equal(x.held.length,1);});
test('stale invalid threshold and duplicate task reject',()=>{assert.throws(()=>execute('stale-task-queue',{rows:[],asOf:'2027-01-15',thresholdDays:0}));const r={id:'x',status:'open',updated:'2027-01-01',priority:'low'};const x=execute('stale-task-queue',{rows:[r,r],asOf:'2027-01-15',thresholdDays:7});assert.equal(x.queue.length,0);assert.equal(x.held.length,2);});
test('quality defaults classify without leaking values',()=>{const x=execute('record-quality-gate');assert.equal(x.checked,5);assert.equal(x.accepted,2);assert.deepEqual(x.held.map(r=>r.row),[2,3,4]);assert.deepEqual(x.warnings,[{row:5,additionalFieldCount:1}]);assert.ok(!JSON.stringify(x).includes('synthetic extra field'));});
test('quality handles optional null and rejects invalid schema',()=>{const x=execute('record-quality-gate',{schema:{q:{type:'integer',required:false,min:0}},rows:[{q:null},{q:-1},{q:2}]});assert.equal(x.accepted,2);assert.equal(x.held[0].errors[0].reason,'below_min');assert.throws(()=>execute('record-quality-gate',{schema:{q:{type:'boolean',required:true,min:0}},rows:[]}));});
test('intake defaults do not transmit or echo messages',()=>{const x=execute('intake-payload-validation');assert.equal(x.ready,1);assert.equal(x.held,5);assert.equal(x.transmitted,false);assert.ok(x.results[0].reasons.includes('duplicate_event_id'));assert.ok(x.results[1].reasons.includes('consent_required'));assert.ok(!JSON.stringify(x).includes('example.org'));});
test('intake rejects malformed ID and oversize text',()=>{const x=execute('intake-payload-validation',{rows:[{eventId:'malformed/id',email:'a@example.org',message:'x'.repeat(501),type:'support_request',consent:true}]});assert.deepEqual(x.results[0].reasons,['invalid_event_id','invalid_message_length']);});
test('catalog duplicate defaults fold compatibility characters, no deletes',()=>{const x=execute('catalog-duplicate-review');assert.deepEqual(x.duplicateGroups.map(g=>g.rows),[[1,2],[4,5]]);assert.deepEqual(x.singleRecordRows,[3]);assert.equal(x.held.length,1);assert.equal(x.deleted,0);});
test('catalog tuple key avoids delimiter collisions and handles missing key',()=>{const x=execute('catalog-duplicate-review',{rows:[{supplier:'a|b',sku:'c'},{supplier:'a',sku:'b|c'},{supplier:'a',sku:null}]});assert.equal(x.duplicateGroups.length,0);assert.deepEqual(x.singleRecordRows,[1,2]);assert.equal(x.held.length,1);});
test('all five reject malformed envelope and over-cap records',()=>{for(const slug of slugs){assert.throws(()=>execute(slug,{rows:{}}));assert.throws(()=>execute(slug,{rows:Array(10001).fill({})}));}});
