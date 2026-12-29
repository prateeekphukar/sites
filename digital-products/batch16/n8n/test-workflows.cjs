const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['household-part-reference-evidence-match','household-service-visit-task-record-reconcile','in-kind-offer-receipt-quantity-reconcile','in-kind-purpose-disposition-evidence-reconcile','utility-bill-period-coverage-audit','utility-bill-line-total-evidence-reconcile'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [parts,visit,offer,purpose,period,total]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('parts exact tuple only, wrong model / manual / unknown part held',()=>{
 const x=execute(parts);assert.deepEqual(routes(x),['matched','held','held','held']);assert.equal(x.knownProposalTuples,4);assert.equal(x.matchedCoverage,25);
});
test('parts duplicate exact tuple, missing proposal admin, missing logical key and wrong version',()=>{
 const f=fixture(parts),p=f.proposals[0],r=f.references[0];
 let x=execute(parts,{...f,proposals:[{...p,proposalId:null}]});assert.equal(x.knownProposalTuples,1);assert.equal(x.matchedCoverage,0);assert.equal(x.results[0].route,'held');
 x=execute(parts,{...f,proposals:[p],references:[r,{...r,refRowId:'NEW'}]});assert.equal(x.results[0].route,'held');
 x=execute(parts,{...f,proposals:[{...p,partAlias:null}]});assert.equal(x.unclassifiedHeld,1);assert.equal(x.matchedCoverage,null);
 x=execute(parts,{...f,proposals:[{...p,version:'V0'}]});assert.equal(x.results[0].route,'held');
});
test('visit known task with missing administrative ID remains denominator',()=>{
 const x=execute(visit);assert.deepEqual(routes(x),['complete','incomplete','missing','held']);assert.equal(x.requiredTasks,4);assert.equal(x.documentedCoverage,25);
});
test('visit repeated, wrong version, after cutoff, unknown subject and blank',()=>{
 const f=fixture(visit),r=f.observations[0],q=f.requiredTasks[0];
 for(const o of [[r,r],[{...r,version:'V0'}],[{...r,observedAt:'2027-02-01T00:00Z'}],[{...r,status:'unknown'}]])assert.equal(execute(visit,{...f,requiredTasks:[q],observations:o}).results[0].route,'held');
 let x=execute(visit,{...f,requiredTasks:[{...q,taskKey:null}],observations:[r]});assert.equal(x.documentedCoverage,null);assert.equal(x.unclassifiedHeld,2);
 x=execute(visit,{...f,requiredTasks:[],observations:[]});assert.equal(x.documentedCoverage,null);
});
test('offer partial vs pending, explicit zero residual, overage invalid',()=>{
 const x=execute(offer);assert.deepEqual(routes(x),['outstanding','complete','held']);assert.deepEqual(x.results.map(r=>r.confirmedAccepted),[6,4,null]);assert.deepEqual(x.results.map(r=>r.residual),[4,0,null]);assert.equal(x.results[0].pending,1);assert.equal(x.results[2].knownRecordedQuantity,5);
});
test('offer bad signed count, wrong unit, duplicate receipt, missing admin and unlinked record',()=>{
 const f=fixture(offer),o=f.offers[0],r=f.receipts[0];
 for(const rs of [[r,r],[{...r,quantity:0}],[{...r,unit:'boxes'}],[{...r,receiptId:null}],[{...r,quantity:2.5}]]){let x=execute(offer,{...f,offers:[o],receipts:rs});assert.equal(x.results[0].route,'held');assert.equal(x.results[0].residual,null);}
 let x=execute(offer,{...f,offers:[{...o,offerRowId:null}],receipts:[r]});assert.equal(x.results[0].confirmedAccepted,null);assert.equal(x.results[0].offerKey,'A');
 x=execute(offer,{...f,offers:[o],receipts:[{...r,offerKey:null}]});assert.equal(x.unclassifiedHeld,1);assert.equal(x.reviewRequired,true);
 x=execute(offer,{...f,offers:[o],receipts:[]});assert.equal(x.results[0].route,'outstanding');assert.equal(x.results[0].confirmedAccepted,0);assert.equal(x.results[0].residual,10);
});
test('purpose lifecycle stage records do not double count, unknown destination held',()=>{
 const x=execute(purpose);assert.deepEqual(routes(x),['outstanding','complete','held']);assert.deepEqual(x.results.map(r=>r.confirmedAtEligibleDestination),[3,4,null]);assert.deepEqual(x.results.map(r=>r.outstanding),[5,0,null]);assert.equal(x.results[0].pendingTransferCount,1);
});
test('purpose duplicate stage, contradictory counts/purpose, reversed timeline, overdraw and pending-only',()=>{
 const f=fixture(purpose),l=f.lots[0],a=f.dispositions[0],r=f.dispositions[1];
 for(const rs of [[r,{...r,eventId:'NEW',evidenceRef:'NEW'}],[a,{...r,quantity:4}],[{...r,purpose:'UNKNOWN'}],[{...a,observedAt:'2027-01-24T00:00Z'},r],[{...r,quantity:9}],[{...r,eventId:null}]]){const x=execute(purpose,{...f,lots:[l],dispositions:rs});assert.equal(x.results[0].route,'held');assert.equal(x.results[0].outstanding,null);}
 let x=execute(purpose,{...f,lots:[l],dispositions:[a]});assert.equal(x.results[0].confirmedAtEligibleDestination,0);assert.equal(x.results[0].outstanding,8);
 x=execute(purpose,{...f,lots:[l],dispositions:[{...r,lotKey:null}]});assert.equal(x.unclassifiedHeld,1);
});
test('period half-open union gap and overlap vs adjacent, reversed invalid',()=>{
 const x=execute(period);assert.deepEqual(routes(x),['exception','complete','held']);assert.deepEqual(x.results.map(r=>r.expectedDays),[10,5,5]);assert.deepEqual(x.results.map(r=>r.coveredDays),[9,5,null]);assert.deepEqual(x.results.map(r=>r.gapDays),[1,0,null]);assert.deepEqual(x.results[0].gaps,[{start:'2027-01-08',end:'2027-01-09',days:1}]);assert.deepEqual(x.results[0].overlaps,[{start:'2027-01-04',end:'2027-01-05',days:1,activeBills:2}]);
});
test('period nested overlaps, duplicate bill ID, unknown unit, extra period, blank no observations',()=>{
 const f=fixture(period),w=f.windows[0],r=f.bills[0];
 let x=execute(period,{...f,windows:[w],bills:[{...r,end:'2027-01-11'},{...r,billId:'N',evidenceRef:'N',start:'2027-01-02',end:'2027-01-04'},{...r,billId:'M',evidenceRef:'M',start:'2027-01-03',end:'2027-01-05'}]});assert.equal(x.results[0].overlapDays,3);assert.equal(x.results[0].coveredDays,10);assert.deepEqual(x.results[0].overlaps.map(y=>y.activeBills),[2,3,2]);
 for(const rs of [[r,r],[{...r,start:'2027-01-00'}],[{...r,end:'2027-01-12'}],[{...r,unit:'UNKNOWN'}],[{...r,billId:null}]])assert.equal(execute(period,{...f,windows:[w],bills:rs}).results[0].route,'held');
 x=execute(period,{...f,windows:[w],bills:[]});assert.equal(x.results[0].coveredDays,0);assert.equal(x.results[0].gapDays,10);
 x=execute(period,{...f,windows:[w],bills:[{...r,cycleKey:null}]});assert.equal(x.unclassifiedHeld,1);
});
test('line amount signed minor units, explicit zero, mismatch and missing held',()=>{
 const x=execute(total);assert.deepEqual(routes(x),['exact','mismatch','held']);assert.deepEqual(x.results.map(r=>r.componentSum),[900,550,null]);assert.deepEqual(x.results.map(r=>r.difference),[0,-50,null]);assert.deepEqual(x.results.map(r=>r.requiredLines),[3,1,2]);assert.deepEqual(x.results.map(r=>r.verifiedLines),[3,1,1]);
});
test('line known required key missing admin ID remains denominator, duplicate/missing unknown currency and zero',()=>{
 const f=fixture(total),s=f.statements[0],ls=f.lines.slice(0,3);
 for(const lines of [[...ls,{...ls[0],lineId:'NEW',evidenceRef:'NEW'}],[...ls.slice(0,2),{...ls[2],lineId:null}],[...ls.slice(0,2),{...ls[2],amount:null}],[...ls.slice(0,2),{...ls[2],currency:'EUR'}],[...ls.slice(0,2),{...ls[2],lineKey:null}]]){const x=execute(total,{...f,statements:[s],lines});assert.equal(x.results[0].requiredLines,3);assert.equal(x.results[0].route,'held');assert.equal(x.results[0].difference,null);}
 let x=execute(total,{...f,statements:[{...s,currency:'ZZZ'}],lines:ls});assert.equal(x.results[0].route,'held');
 x=execute(total,{...f,statements:[{...s,declaredTotal:0,requiredKeys:['ZERO']}],lines:[ls[2]]});assert.equal(x.results[0].difference,0);
});
test('all workflows strict cutoff, offset-equivalent and invalid input envelope',()=>{
 for(const s of slugs){const f=fixture(s);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);assert.throws(()=>execute(s,{...f,cutoff:'2027-02-30T12:00Z'}),/cutoff/);assert.equal(execute(s,{...f,cutoff:'2027-01-31T17:30+05:30'}).cutoff,'2027-01-31T12:00Z');assert.throws(()=>evaluate(read(s).nodes[2].parameters.jsCode,[]),/envelope/);}
});
