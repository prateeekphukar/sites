const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['garden-harvest-container-net-weight-reconcile','garden-harvest-disposition-quantity-reconcile','translation-word-count-category-total-reconcile','translation-glossary-required-term-review-coverage','art-commission-stage-version-sequence-audit','art-edition-number-delivery-audit'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [net,disposition,words,glossary,stage,edition]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('net gross less tare exact, mismatch, explicit zero and missing admin',()=>{
 const x=execute(net);assert.deepEqual(routes(x),['exact','mismatch','exact','held']);assert.deepEqual(x.results.map(r=>r.calculatedNet),[4.5,4,0,null]);assert.deepEqual(x.results.map(r=>r.difference),[0,1,0,null]);assert.deepEqual(x.results.map(r=>r.requiredContainers),[2,1,1,1]);
});
test('net reversed, mixed units, duplicate, extra, missing weight/admin, unlinked attribute and decimal arithmetic',()=>{
 const f=fixture(net),b=f.batches[0],rs=f.containerRecords.slice(0,2);
 for(const containerRecords of [[...rs,rs[0]],rs.slice(0,1),[rs[0],{...rs[1],gross:0}],[rs[0],{...rs[1],tare:null}],[rs[0],{...rs[1],unit:'lb'}],[...rs,{...rs[0],containerKey:'EXTRA',recordId:'NEW',evidenceRef:'NEW'}],[rs[0],{...rs[1],recordId:null}],[rs[0],{...rs[1],version:'V0'}]])assert.equal(execute(net,{...f,batches:[b],containerRecords}).results[0].route,'held');
 let x=execute(net,{...f,batches:[{...b,batchRowId:null}],containerRecords:rs});assert.equal(x.results[0].requiredContainers,2);assert.equal(x.results[0].calculatedNet,null);
 x=execute(net,{...f,batches:[b],containerRecords:[...rs,{...rs[0],batchKey:null,recordId:'NEW',evidenceRef:'NEW'}]});assert.equal(x.unclassifiedHeld,1);assert.equal(x.results[0].calculatedNet,null);
 x=execute(net,{...f,batches:[{...b,reportedNet:.3}],containerRecords:[{...rs[0],gross:.2,tare:.1},{...rs[1],gross:.3,tare:.1}]});assert.equal(x.results[0].difference,0);
});
test('disposition partial quantity, explicit affirmed no events, over-allocation held',()=>{
 const x=execute(disposition);assert.deepEqual(routes(x),['outstanding','complete','complete','held','held']);assert.deepEqual(x.results.map(r=>r.allocated),[7,5,0,null,null]);assert.deepEqual(x.results.map(r=>r.remaining),[3,0,0,null,null]);assert.deepEqual(x.results[0].byKind,{retained:4,shared:2,recorded_loss:1,other:0});
});
test('disposition invalid/duplicate or unclassified scope, whole count and completeness/affirmation',()=>{
 const f=fixture(disposition),b=f.batches[0],rs=f.dispositions.slice(0,3);
 for(const dispositions of [[...rs,rs[0]],[{...rs[0],quantity:null}],[{...rs[0],quantity:-1}],[{...rs[0],unit:'count'}],[{...rs[0],kind:'unknown'}],[{...rs[0],dispositionId:null}],[{...rs[0],observedAt:'2027-01-19T00:00Z'}],[]])assert.equal(execute(disposition,{...f,batches:[b],dispositions}).results[0].route,'held');
 let x=execute(disposition,{...f,batches:[{...b,recordsComplete:false}],dispositions:rs});assert.equal(x.results[0].allocated,null);
 x=execute(disposition,{...f,batches:[{...b,unit:'count'}],dispositions:[{...rs[0],unit:'count',quantity:1.5}]});assert.equal(x.results[0].route,'held');
 x=execute(disposition,{...f,batches:[b],dispositions:[...rs,{...rs[0],batchKey:null,dispositionId:'NEW',evidenceRef:'NEW'}]});assert.equal(x.results[0].allocated,null);assert.equal(x.unclassifiedHeld,1);
 x=execute(disposition,{...f,batches:[b],dispositions:[{...rs[0],quantity:0}]});assert.equal(x.results[0].allocated,0);assert.equal(x.results[0].remaining,10);
});
test('word count total exact and mismatch, zero explicit vs missing, known admin-held count',()=>{
 const x=execute(words);assert.deepEqual(routes(x),['exact','mismatch','held','held']);assert.deepEqual(x.results.map(r=>r.calculatedTotal),[120,11,null,null]);assert.deepEqual(x.results.map(r=>r.difference),[0,1,null,null]);assert.deepEqual(x.results.map(r=>r.requiredCategories),[5,2,2,1]);
});
test('word count duplicate, mixed report/language, unknown category, noninteger, explicit zero, unlinked',()=>{
 const f=fixture(words),r=f.reports[0],rs=f.categoryRecords.slice(0,5);
 for(const categoryRecords of [[...rs,rs[0]],rs.slice(0,4),[...rs.slice(0,4),{...rs[4],wordCount:null}],[...rs.slice(0,4),{...rs[4],wordCount:1.5}],[...rs.slice(0,4),{...rs[4],documentRevision:'D0'}],[...rs.slice(0,4),{...rs[4],targetLanguageAlias:'OTHER'}],[...rs,{...rs[0],category:'unknown',recordId:'NEW',evidenceRef:'NEW'}]])assert.equal(execute(words,{...f,reports:[r],categoryRecords}).results[0].route,'held');
 let x=execute(words,{...f,reports:[{...r,reportRowId:null}],categoryRecords:rs});assert.equal(x.results[0].requiredCategories,5);assert.equal(x.results[0].calculatedTotal,null);
 x=execute(words,{...f,reports:[{...r,reportedTotal:0}],categoryRecords:rs.map(r=>({...r,wordCount:0}))});assert.equal(x.results[0].difference,0);
 x=execute(words,{...f,reports:[r],categoryRecords:[...rs,{...rs[0],reportKey:null,recordId:'NEW',evidenceRef:'NEW'}]});assert.equal(x.results[0].calculatedTotal,null);
});
test('glossary explicit mismatch and not reviewed, missing required and optional distinct',()=>{
 const x=execute(glossary);assert.deepEqual(routes(x),['matched','mismatch','not_reviewed','held','held','optional_absent']);assert.equal(x.requiredTerms,5);assert.equal(x.reviewedCoverage,40);assert.equal(x.matchedCoverage,20);assert.equal(x.unclassifiedHeld,1);
});
test('glossary duplicate/wrong document or glossary revision/language, missing admin, unknown required',()=>{
 const f=fixture(glossary),e=f.expectedTerms[0],r=f.termReviews[0];
 for(const termReviews of [[r,r],[{...r,glossaryRevision:'G0'}],[{...r,documentRevision:'D0'}],[{...r,targetLanguageAlias:'OTHER'}],[{...r,outcome:null}],[{...r,reviewId:null}],[{...r,observedAt:'2027-01-19T00:00Z'}]])assert.equal(execute(glossary,{...f,expectedTerms:[e],termReviews}).results[0].route,'held');
 let x=execute(glossary,{...f,expectedTerms:[{...e,termRowId:null}],termReviews:[r]});assert.equal(x.requiredTerms,1);assert.equal(x.matchedCoverage,0);
 x=execute(glossary,{...f,expectedTerms:[{...e,termKey:null}],termReviews:[r]});assert.equal(x.matchedCoverage,null);
});
test('stage sequence accepts first, earlier later-stage rejected and propagates, optional excluded',()=>{
 const x=execute(stage);assert.deepEqual(routes(x),['matched','held','held','not_accepted','optional_absent','held']);assert.equal(x.requiredStages,5);assert.equal(x.acceptedSequenceCoverage,20);assert.equal(x.results[1].reason,'predecessor_not_accepted_before');
});
test('stage normalized time, missing predecessor, duplicate ordinal, optional not gate, stale admin',()=>{
 const f=fixture(stage),e=f.expectedStages[0],q=f.expectedStages[1],r=f.stageRecords[0],s=f.stageRecords[1];
 let x=execute(stage,{...f,expectedStages:[e,q],stageRecords:[r,{...s,observedAt:'2027-01-22T15:00+05:30'}]});assert.deepEqual(routes(x),['matched','matched']);
 x=execute(stage,{...f,expectedStages:[e,q],stageRecords:[r,{...s,observedAt:'2027-01-22T14:30+05:30'}]});assert.deepEqual(routes(x),['matched','held']);
 x=execute(stage,{...f,expectedStages:[e,q],stageRecords:[s]});assert.deepEqual(routes(x),['missing','held']);
 x=execute(stage,{...f,expectedStages:[e,{...q,ordinal:1}],stageRecords:[r,s]});assert.deepEqual(routes(x),['held','held']);
 x=execute(stage,{...f,expectedStages:[{...e,requirement:'optional'},q],stageRecords:[s]});assert.equal(x.acceptedSequenceCoverage,100);
 x=execute(stage,{...f,expectedStages:[{...e,stageRowId:null}],stageRecords:[r]});assert.equal(x.requiredStages,1);assert.equal(x.acceptedSequenceCoverage,0);
 for(const stageRecords of [[r,r],[{...r,itemRevision:'R0'}],[{...r,observedAt:'2027-01-22T09:00'}],[{...r,recordId:null}]])assert.equal(execute(stage,{...f,expectedStages:[e],stageRecords}).results[0].route,'held');
});
test('edition exact reserved/delivered, explicit void mismatch, missing admin and missing record',()=>{
 const x=execute(edition);assert.deepEqual(routes(x),['exact','exact','mismatch','held','missing']);assert.equal(x.requiredNumbers,5);assert.equal(x.exactCoverage,40);assert.equal(x.results[2].recordedState,'void');assert.equal(x.results[4].recordedState,null);assert.equal(x.unclassifiedHeld,2);
});
test('edition repeated number, stale revision, unknown/out-of-range number, missing admin',()=>{
 const f=fixture(edition),e=f.expectedNumbers[0],r=f.issueRecords[0];
 for(const issueRecords of [[r,r],[{...r,editionRevision:'R1'}],[{...r,state:null}],[{...r,recordId:null}],[{...r,number:0}]])assert.notEqual(execute(edition,{...f,expectedNumbers:[e],issueRecords}).results[0].route,'exact');
 let x=execute(edition,{...f,expectedNumbers:[{...e,numberRowId:null}],issueRecords:[r]});assert.equal(x.requiredNumbers,1);assert.equal(x.exactCoverage,0);
 x=execute(edition,{...f,expectedNumbers:[{...e,number:11}],issueRecords:[r]});assert.equal(x.exactCoverage,null);assert.equal(x.unclassifiedHeld,2);
});
test('all strict scope effective/cutoff with offset equivalence and malformed envelope',()=>{
 for(const s of slugs){const f=fixture(s);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);assert.throws(()=>execute(s,{...f,scope:{...f.scope,effectiveAt:'2027-02-01T00:00Z'}}),/effectiveAt/);assert.equal(execute(s,{...f,cutoff:'2027-01-31T17:30+05:30'}).cutoff,'2027-01-31T12:00Z');assert.throws(()=>evaluate(read(s).nodes[2].parameters.jsCode,[]),/envelope/);}
});
