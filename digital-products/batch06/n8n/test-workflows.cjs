"use strict";
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=["scope-baseline-delta","handoff-exception-remediation","support-policy-escalation","client-feedback-conflict-resolution","change-impact-dependency-review","acceptance-defect-retest-coverage"];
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
test('scope baseline remains immutable; valid delta and version mismatch',()=>{const f=fixture('scope-baseline-delta'),before=JSON.stringify(f);const x=execute('scope-baseline-delta',f);assert.equal(JSON.stringify(f),before);assert.equal(x.baselineHours,6);assert.deepEqual(x.results.map(r=>[r.changeId,r.deltaHours,r.route]),[['C1',2,'ready_for_owner_review'],['C2',null,'held'],['C3',3,'ready_for_owner_review'],['C4',null,'held']]);assert.equal(x.appliedChanges+x.approvalsMade,0);});
test('scope duplicate target, stale baseline, and invalid baseline rejected',()=>{const f=fixture('scope-baseline-delta'),r=f.rows[0],x=execute('scope-baseline-delta',{...f,rows:[r,{...r,changeId:'C9'}]});assert.ok(x.results.every(z=>z.reasons.includes('multiple_proposals_same_target')&&z.deltaHours===null));assert.throws(()=>execute('scope-baseline-delta',{...f,baseline:{...f.baseline,items:[f.baseline.items[0],f.baseline.items[0]]}}));});
test('handoff fixture evidence, owners and current retest',()=>{const x=execute('handoff-exception-remediation');assert.equal(x.evidenceReady,1);assert.equal(x.closed,0);assert.equal(x.results[0].overdue,true);assert.ok(x.results[2].reasons.includes('independent_retest_required'));assert.ok(x.results[2].reasons.includes('retest_version_mismatch'));assert.ok(x.results[3].reasons.includes('retest_failed'));});
test('handoff duplicate IDs and invalid config hold',()=>{const f=fixture('handoff-exception-remediation'),r=f.rows[1];const x=execute('handoff-exception-remediation',{...f,rows:[r,r]});assert.equal(x.evidenceReady,0);assert.ok(x.results.every(r=>r.route==='hold_invalid'));assert.throws(()=>execute('handoff-exception-remediation',{...f,asOf:'2027-02-30'}));});
test('support missing, contradictory, stale, sensitive routes held; no text echoed',()=>{const x=execute('support-policy-escalation');assert.equal(x.held,4);assert.equal(x.results[0].route,'standard_review');assert.ok(x.results[1].reasons.includes('contradictory_matching_rules'));assert.ok(x.results[2].reasons.includes('stale_or_missing_policy_version'));assert.ok(x.results[3].reasons.includes('possible_sensitive_pattern'));assert.ok(x.results[4].reasons.includes('no_matching_current_rule'));assert.ok(!JSON.stringify(x).includes('sample@example.org'));assert.equal(x.repliesSent,0);});
test('support claimed rule conflict, duplicate cases and malformed identifiers',()=>{const f=fixture('support-policy-escalation'),r=f.rows[0];let x=execute('support-policy-escalation',{...f,rows:[{...r,claimedRoute:'specialist_review'}]});assert.ok(x.results[0].reasons.includes('claimed_route_conflict'));x=execute('support-policy-escalation',{...f,rows:[r,r,{...r,caseId:'raw@example.org'}]});assert.equal(x.held,3);assert.equal(x.results[2].caseId,null);assert.ok(!JSON.stringify(x).includes('raw@example.org'));});
test('feedback highest authority, dissent, equal-rank conflict and stale version',()=>{const x=execute('client-feedback-conflict-resolution');assert.deepEqual(x.reviews.map(r=>[r.itemId,r.candidateChoice,r.route]),[['D1','keep','review_with_dissent'],['D2',null,'hold_same_rank_conflict'],['D4','change','ready_for_owner_review']]);assert.deepEqual(x.reviews[0].lowerAuthorityDissent,['F2']);assert.deepEqual(x.held[0].reasons,['stale_or_missing_version']);assert.equal(x.decisionsApplied,0);});
test('feedback rejects duplicate IDs and ambiguous role order',()=>{const f=fixture('client-feedback-conflict-resolution'),r=f.rows[0];const x=execute('client-feedback-conflict-resolution',{...f,rows:[r,r,{...r,feedbackId:'NEW',role:'unknown'}]});assert.equal(x.reviews.length,0);assert.equal(x.held.length,3);assert.throws(()=>execute('client-feedback-conflict-resolution',{...f,authorityOrder:['a','a']}));});
test('dependency graph direct/transitive reachability distinct and isolated',()=>{const x=execute('change-impact-dependency-review');assert.equal(x.graphStatus,'acyclic');assert.deepEqual(x.results[0].direct,['B','C']);assert.deepEqual(x.results[0].downstream,['B','C','D']);assert.deepEqual(x.results[2].downstream,[]);assert.ok(x.results[3].reasons.includes('graph_version_mismatch'));assert.ok(x.results[4].reasons.includes('unknown_node'));assert.equal(x.changesApplied,0);});
test('dependency cycle fails closed, unknown/duplicate edges rejected',()=>{const f=fixture('change-impact-dependency-review');const x=execute('change-impact-dependency-review',{...f,edges:[...f.edges,{from:'D',to:'A'}]});assert.equal(x.graphStatus,'cycle_detected');assert.deepEqual(x.results,[]);assert.deepEqual(x.unresolvedNodes,['A','B','C','D']);assert.throws(()=>execute('change-impact-dependency-review',{...f,edges:[{from:'A',to:'Z'}]}));assert.throws(()=>execute('change-impact-dependency-review',{...f,edges:[f.edges[0],f.edges[0]]}));});
test('acceptance coverage requires current version acceptance tests and defect retest',()=>{const x=execute('acceptance-defect-retest-coverage');assert.equal(x.overall,'review_blockers_present');assert.equal(x.reviews[0].route,'evidence_ready_for_review');assert.deepEqual(x.reviews[1].gaps,[{testId:'T3',reason:'current_pass_evidence_required'},{defectId:'D2',reason:'current_defect_retest_evidence_required'}]);assert.deepEqual(x.reviews[2].gaps,[{defectId:'D3',reason:'current_defect_retest_evidence_required'}]);assert.equal(x.releaseApproved,false);});
test('acceptance duplicate evidence, unmapped records and duplicate test mapping held/rejected',()=>{const f=fixture('acceptance-defect-retest-coverage'),x=execute('acceptance-defect-retest-coverage',{...f,rows:[...f.rows,f.rows[0],{...f.rows[0],testId:'UNKNOWN'}]});assert.equal(x.unmapped.length,1);assert.ok(x.reviews[0].gaps.some(g=>g.reason==='ambiguous_test_records'));assert.throws(()=>execute('acceptance-defect-retest-coverage',{...f,requirements:[{requirementId:'A',tests:['X']},{requirementId:'B',tests:['X']}]}));});
test('all six reject malformed envelope and over-cap arrays',()=>{for(const slug of slugs){assert.throws(()=>execute(slug,{rows:{}}));assert.throws(()=>execute(slug,{rows:Array(10001).fill({})}));}});
