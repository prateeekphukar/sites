const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['decorative-print-spool-usage-balance-reconcile','decorative-print-batch-piece-outcome-reconcile','pottery-studio-piece-pickup-evidence','pottery-test-tile-record-identity-reconcile','backup-snapshot-window-evidence-audit','backup-restore-sample-verification-coverage'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [spool,pieces,pickup,tile,window,restore]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('spool recorded opening minus usage, mismatch, explicit affirmed zero, excess/incomplete held',()=>{
 const x=execute(spool);assert.deepEqual(routes(x),['exact','mismatch','exact','held','held']);assert.deepEqual(x.results.map(r=>r.calculatedClosing),[70,45,0,null,null]);assert.deepEqual(x.results.map(r=>r.difference),[0,5,0,null,null]);
});
test('spool duplicate, negative/missing, wrong unit/revision, outside window, no usage ambiguity, unlinked scope',()=>{
 const f=fixture(spool),s=f.spools[0],rs=f.usageRecords.slice(0,2);
 for(const usageRecords of [[...rs,rs[0]],[{...rs[0],usedGrams:null}],[{...rs[0],usedGrams:-1}],[{...rs[0],unit:'kg'}],[{...rs[0],spoolRevision:'R0'}],[{...rs[0],observedAt:s.windowEnd}],[{...rs[0],decorativeKind:'OTHER'}],[]])assert.equal(execute(spool,{...f,spools:[s],usageRecords}).results[0].route,'held');
 let x=execute(spool,{...f,spools:[{...s,logComplete:false}],usageRecords:rs});assert.equal(x.results[0].usedGrams,null);
 x=execute(spool,{...f,spools:[s],usageRecords:[...rs,{...rs[0],spoolAlias:null,usageId:'NEW',evidenceRef:'NEW'}]});assert.equal(x.unclassifiedHeld,1);assert.equal(x.results[0].calculatedClosing,null);
 x=execute(spool,{...f,spools:[{...s,openingGrams:.3,closingGrams:0}],usageRecords:[{...rs[0],usedGrams:.1},{...rs[1],usedGrams:.2}]});assert.equal(x.results[0].difference,0);
});
test('piece human recorded outcomes and not produced distinct missing, no incomplete numeric total',()=>{
 const x=execute(pieces);assert.deepEqual(routes(x),['complete','complete','complete','held','missing']);assert.equal(x.requiredPieces,5);assert.equal(x.recordedCoverage,60);assert.equal(x.knownAccepted,1);assert.equal(x.knownRejected,1);assert.equal(x.knownNotProduced,1);assert.equal(x.completeNumericComparison,false);assert.equal(x.differences,null);
});
test('piece complete numeric reconcile, declared mismatch, wrong revision, duplicate, missing admin and unidentified',()=>{
 const f=fixture(pieces),es=f.expectedPieces.slice(0,3),rs=f.pieceRecords.slice(0,3);
 let x=execute(pieces,{...f,expectedPieces:es,pieceRecords:rs});assert.equal(x.completeNumericComparison,true);assert.deepEqual(x.differences,{attempted:0,accepted:0,rejected:0});
 x=execute(pieces,{...f,expectedPieces:es,pieceRecords:rs,declaredTotals:[{...f.declaredTotals[0],attempted:3,accepted:2}]});assert.deepEqual(x.differences,{attempted:-1,accepted:-1,rejected:0});assert.equal(x.reviewRequired,true);
 for(const pieceRecords of [[...rs,rs[0]],[{...rs[0],batchRevision:'R0'}],[{...rs[0],recordId:null}],[{...rs[0],outcome:null}]])assert.equal(execute(pieces,{...f,expectedPieces:es,pieceRecords}).differences,null);
 x=execute(pieces,{...f,expectedPieces:[{...es[0],pieceRowId:null}],pieceRecords:[rs[0]]});assert.equal(x.requiredPieces,1);assert.equal(x.recordedCoverage,0);
 x=execute(pieces,{...f,expectedPieces:[{...es[0],pieceToken:null}],pieceRecords:[rs[0]]});assert.equal(x.recordedCoverage,null);
});
test('pickup collected vs waiting vs explicit missing and absent, admin denominator',()=>{
 const x=execute(pickup);assert.deepEqual(routes(x),['complete','waiting','recorded_missing','held','missing_observation']);assert.equal(x.requiredPieces,5);assert.equal(x.collectedCoverage,20);assert.equal(x.unclassifiedHeld,1);
});
test('pickup repeated, wrong coded owner, stale revision or time, missing admin vs missing alias',()=>{
 const f=fixture(pickup),e=f.expectedPieces[0],r=f.pickupRecords[0];
 for(const pickupRecords of [[r,r],[{...r,ownerAlias:'OTHER'}],[{...r,batchRevision:'R0'}],[{...r,observedAt:'2027-01-19T00:00Z'}],[{...r,recordId:null}],[{...r,state:null}]])assert.equal(execute(pickup,{...f,expectedPieces:[e],pickupRecords}).results[0].route,'held');
 let x=execute(pickup,{...f,expectedPieces:[{...e,pieceRowId:null}],pickupRecords:[r]});assert.equal(x.requiredPieces,1);assert.equal(x.collectedCoverage,0);
 x=execute(pickup,{...f,expectedPieces:[{...e,pieceAlias:null}],pickupRecords:[r]});assert.equal(x.collectedCoverage,null);
});
test('tile exact tag/label, not recorded distinct missing, identity mismatch held',()=>{
 const x=execute(tile);assert.deepEqual(routes(x),['matched','not_recorded','held','held','missing']);assert.equal(x.requiredTiles,5);assert.equal(x.matchedCoverage,20);assert.deepEqual(x.results[2].mismatches,['appearanceAlias']);
});
test('tile duplicate tag/record, stale revision, incorrect reference, no result ambiguity and admin missing',()=>{
 const f=fixture(tile),e=f.expectedTiles[0],r=f.tileRecords[0];
 for(const tileRecords of [[r,r],[{...r,recordRevision:'R0'}],[{...r,tagAlias:'OTHER'}],[{...r,referenceAlias:'OTHER'}],[{...r,outcome:'not_recorded'}],[{...r,appearanceAlias:null}],[{...r,recordId:null}]])assert.equal(execute(tile,{...f,expectedTiles:[e],tileRecords}).results[0].route,'held');
 let x=execute(tile,{...f,expectedTiles:[{...e,tileRowId:null}],tileRecords:[r]});assert.equal(x.requiredTiles,1);assert.equal(x.matchedCoverage,0);
 x=execute(tile,{...f,expectedTiles:[e,{...f.expectedTiles[1],tagAlias:e.tagAlias}],tileRecords:[r,f.tileRecords[1]]});assert.deepEqual(routes(x),['held','held']);
 x=execute(tile,{...f,expectedTiles:[{...e,tileAlias:null}],tileRecords:[r]});assert.equal(x.matchedCoverage,null);
});
test('snapshot window succeeded failed not run distinct, missing admin and optional',()=>{
 const x=execute(window);assert.deepEqual(routes(x),['complete','failed','not_run','held','missing','optional_absent']);assert.equal(x.requiredWindows,5);assert.equal(x.succeededCoverage,20);assert.equal(x.unclassifiedHeld,1);
});
test('snapshot window exact boundary, overlapping windows, duplicate and same snapshot alias reuse',()=>{
 const f=fixture(window),e=f.expectedWindows[0],q=f.expectedWindows[1],r=f.snapshotRecords[0],s=f.snapshotRecords[1];
 for(const snapshotRecords of [[r,r],[{...r,observedAt:e.windowEnd}],[{...r,observedAt:'2027-01-21T07:59Z'}],[{...r,policyRevision:'P0'}],[{...r,snapshotAlias:null}],[{...r,status:'not_run'}],[{...r,recordId:null}]])assert.equal(execute(window,{...f,expectedWindows:[e],snapshotRecords}).results[0].route,'held');
 let x=execute(window,{...f,expectedWindows:[e],snapshotRecords:[{...r,observedAt:e.windowStart}]});assert.equal(x.succeededCoverage,100);
 x=execute(window,{...f,expectedWindows:[e,{...q,windowStart:'2027-01-21T09:00Z',windowEnd:'2027-01-21T11:00Z'}],snapshotRecords:[r,{...s,observedAt:'2027-01-21T10:00Z'}]});assert.deepEqual(routes(x),['held','held']);
 x=execute(window,{...f,expectedWindows:[e,q],snapshotRecords:[r,{...s,status:'succeeded',snapshotAlias:r.snapshotAlias}]});assert.deepEqual(routes(x),['held','held']);
 x=execute(window,{...f,expectedWindows:[{...e,windowRowId:null}],snapshotRecords:[r]});assert.equal(x.requiredWindows,1);assert.equal(x.succeededCoverage,0);
 x=execute(window,{...f,expectedWindows:[{...e,windowKey:null}],snapshotRecords:[r]});assert.equal(x.succeededCoverage,null);
});
test('restore sample zero bytes exact, fingerprint mismatch, explicit not retrieved vs missing',()=>{
 const x=execute(restore);assert.deepEqual(routes(x),['matched','mismatch','not_retrieved','held','missing']);assert.equal(x.requiredSamples,5);assert.equal(x.matchedCoverage,20);assert.equal(x.results[0].observedBytes,0);assert.deepEqual(x.results[1].mismatches,['fingerprintLabel']);assert.equal(x.results[2].observedBytes,null);assert.equal(x.unclassifiedHeld,1);
});
test('restore repeated sample, missing bytes vs zero, stale run/snapshot, admin missing vs unidentified',()=>{
 const f=fixture(restore),e=f.expectedSamples[0],r=f.sampleRecords[0];
 for(const sampleRecords of [[r,r],[{...r,byteCount:null}],[{...r,byteCount:-1}],[{...r,byteCount:0.5}],[{...r,fingerprintLabel:null}],[{...r,state:'not_retrieved'}],[{...r,snapshotAlias:'OTHER'}],[{...r,runRevision:'R0'}],[{...r,recordId:null}]])assert.equal(execute(restore,{...f,expectedSamples:[e],sampleRecords}).results[0].route,'held');
 let x=execute(restore,{...f,expectedSamples:[{...e,sampleRowId:null}],sampleRecords:[r]});assert.equal(x.requiredSamples,1);assert.equal(x.matchedCoverage,0);
 x=execute(restore,{...f,expectedSamples:[{...e,objectAlias:null}],sampleRecords:[r]});assert.equal(x.matchedCoverage,null);
});
test('all strict scope effective/cutoff with offset equivalence and malformed envelope',()=>{
 for(const s of slugs){const f=fixture(s);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);assert.throws(()=>execute(s,{...f,scope:{...f.scope,effectiveAt:'2027-02-01T00:00Z'}}),/effectiveAt/);assert.equal(execute(s,{...f,cutoff:'2027-01-31T17:30+05:30'}).cutoff,'2027-01-31T12:00Z');assert.throws(()=>evaluate(read(s).nodes[2].parameters.jsCode,[]),/envelope/);}
});
