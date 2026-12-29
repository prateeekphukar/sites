const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['trip-expense-explicit-share-reconcile','trip-settlement-record-balance-reconcile','book-edition-copy-identity-reconcile','book-series-volume-ownership-coverage','scan-page-order-completeness-reconcile','scan-index-field-evidence-comparison'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [expense,settlement,edition,series,page,index]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('expense exact explicit shares incl zero, missing obligation held, known net conserved',()=>{
 const x=execute(expense);assert.deepEqual(routes(x),['recorded_reconciled','recorded_reconciled','held']);assert.deepEqual(x.knownOnlyBalances.map(r=>r.knownNetMinor),[500,-400,-100]);assert.equal(x.knownNetSum,0);assert.equal(x.completeRecordReconciliation,false);assert.equal(x.paymentsInitiated,0);
});
test('expense duplicate, same currency and exact sum, wrong version, negative or fractional minor units',()=>{
 const f=fixture(expense),e=f.expenses[0],s=f.shares.slice(0,3);
 let x=execute(expense,{...f,expenses:[e],shares:s});assert.equal(x.completeRecordReconciliation,true);assert.equal(x.knownNetSum,0);
 for(const v of [{...s[0],amountMinor:401},{...s[0],amountMinor:-1},{...s[0],amountMinor:0.5},{...s[0],currency:'USD'},{...s[0],version:'V0'}]){x=execute(expense,{...f,expenses:[e],shares:[v,s[1],s[2]]});assert.equal(x.results[0].route,'held');assert.deepEqual(x.knownOnlyBalances.map(r=>r.knownNetMinor),[0,0,0]);}
 x=execute(expense,{...f,expenses:[e],shares:[...s,s[0]]});assert.equal(x.results[0].route,'held');
 x=execute(expense,{...f,participants:[...f.participants,f.participants[0]],expenses:[e],shares:s});assert.equal(x.knownOnlyBalances,null);
});
test('expense future cutoff valid exact offset, unknown payer and empty roster hold',()=>{
 const f=fixture(expense),e=f.expenses[0],s=f.shares.slice(0,3);
 assert.equal(execute(expense,{...f,expenses:[{...e,paidAt:'2027-01-31T17:30+05:30'}],shares:s}).results[0].route,'recorded_reconciled');
 assert.equal(execute(expense,{...f,expenses:[{...e,paidAt:'2027-01-31T17:31+05:30'}],shares:s}).results[0].route,'held');
 assert.equal(execute(expense,{...f,expenses:[{...e,payerId:'UNKNOWN'}],shares:s}).results[0].route,'held');
 assert.equal(execute(expense,{...f,participants:[],expenses:[],shares:[]}).knownOnlyBalances,null);
});
test('settlement opening approved zero sum, signed net adjustment and held currency/self',()=>{
 const x=execute(settlement);assert.deepEqual(routes(x),['recorded_applied','recorded_applied','held','held']);assert.deepEqual(x.knownOnlyBalances.map(r=>r.knownNetMinor),[200,-200,0]);assert.equal(x.knownNetSum,0);assert.equal(x.transferSuggestionsGenerated,0);assert.equal(x.paymentsInitiated,0);
});
test('settlement invalid opening sum/status, duplicate transfer and cutoff, exact zero balance no suggestion',()=>{
 const f=fixture(settlement),t=f.transfers[0];
 let x=execute(settlement,{...f,opening:[{...f.opening[0],netMinor:501},...f.opening.slice(1)],transfers:[t]});assert.equal(x.openingValid,false);assert.equal(x.knownOnlyBalances,null);
 x=execute(settlement,{...f,scope:{...f.scope,status:'draft'},transfers:[t]});assert.equal(x.openingValid,false);
 x=execute(settlement,{...f,transfers:[t,t]});assert.ok(x.results.every(r=>r.route==='held'));assert.deepEqual(x.knownOnlyBalances.map(r=>r.knownNetMinor),[500,-400,-100]);
 x=execute(settlement,{...f,transfers:[{...t,recordedAt:'2027-01-19T09:00Z'},{...t,transferId:'NEW',evidenceRef:'NEW',recordedAt:'2027-01-31T12:01Z'}]});assert.ok(x.results.every(r=>r.route==='held'));
 x=execute(settlement,{...f,transfers:[{...t,amountMinor:400},f.transfers[1]]});assert.deepEqual(x.knownOnlyBalances.map(r=>r.knownNetMinor),[0,0,0]);assert.equal(x.reviewRequired,false);
});
test('edition distinct copy IDs legitimate copies, ISBN10 to ISBN13 equivalent, wishlist/metadata/unknown',()=>{
 const x=execute(edition);assert.deepEqual(routes(x),['recorded_owned_copy','recorded_owned_copy','not_recorded_owned','held','ownership_unknown']);assert.equal(x.ownedCopyCount,2);assert.equal(x.ownedDistinctEditionCount,1);assert.equal(x.results[0].normalizedISBN,'9780000000002');assert.equal(x.externalBookLookup,false);
});
test('edition duplicate copy ID, wrong ISBN check digit, metadata conflict and no external lookup',()=>{
 const f=fixture(edition),r=f.copies[0];let x=execute(edition,{...f,copies:[r,r]});assert.equal(x.ownedCopyCount,0);assert.equal(x.results[0].route,'held');
 x=execute(edition,{...f,copies:[{...r,isbn:'9780000000003'}]});assert.equal(x.results[0].route,'held');
 x=execute(edition,{...f,copies:[{...r,languageAlias:'LANG-B'}]});assert.equal(x.results[0].route,'held');
 x=execute(edition,{...f,copies:[{...r,isbn:'0 000 00000 0'}]});assert.equal(x.results[0].route,'recorded_owned_copy');assert.equal(x.results[0].normalizedISBN,'9780000000002');
});
test('series required exact edition coverage multiple copies count once, borrowed/unknown/optional separated',()=>{
 const x=execute(series);assert.deepEqual(routes(x),['recorded_owned_coverage','missing_owned_copy','held','optional_not_owned']);assert.equal(x.results[0].ownedCopyCount,2);assert.equal(x.requiredDistinct,3);assert.equal(x.ownedCoveredDistinct,1);assert.ok(Math.abs(x.coveragePercent-100/3)<1e-10);assert.equal(x.bookLookupPerformed,false);
});
test('series reused copy across volumes, stale version, wrong edition and zero denominator hold',()=>{
 const f=fixture(series),a=f.copies[0],b=f.copies[2];let x=execute(series,{...f,copies:[a,{...b,copyId:a.copyId,status:'owned'}]});assert.equal(x.results[0].route,'held');assert.equal(x.results[1].route,'held');
 x=execute(series,{...f,copies:[{...a,version:'V0'}]});assert.equal(x.results[0].route,'held');
 x=execute(series,{...f,copies:[{...a,editionKey:'WRONG'}]});assert.equal(x.results[0].route,'missing_owned_copy');assert.ok(x.results.some(r=>r.editionKey==='WRONG'&&r.route==='held'));
 assert.equal(execute(series,{...f,requiredVolumes:[f.requiredVolumes[3]],copies:[]}).coveragePercent,null);
});
test('series duplicate required pair counts once and conflicting required scope null',()=>{
 const f=fixture(series),r=f.requiredVolumes[0],c=f.copies[0];
 let x=execute(series,{...f,requiredVolumes:[r,r],copies:[c]});assert.equal(x.requiredDistinct,1);assert.equal(x.ownedCoveredDistinct,0);assert.equal(x.results[0].route,'held');
 x=execute(series,{...f,requiredVolumes:[r,{...r,required:false}],copies:[c]});assert.equal(x.coveragePercent,null);
});
test('scan ordered complete, swapped positions, duplicate/extra/gap/wrong version and zero expected held',()=>{
 const x=execute(page);assert.deepEqual(routes(x),['recorded_complete_order','order_mismatch','held','held']);assert.deepEqual(x.results[1].orderMismatches,[{sourceOrdinal:1,exportPosition:2},{sourceOrdinal:2,exportPosition:1}]);assert.deepEqual(x.results[2].missingSourceOrdinals,[2,3]);assert.deepEqual(x.results[2].extraSourceOrdinals,[4]);assert.deepEqual(x.results[2].duplicateSourceOrdinals,[1]);assert.equal(x.results[2].invalid.length,1);assert.equal(x.filesRead,0);assert.equal(x.ocrPerformed,false);
});
test('scan repeated export position, duplicate evidence, noninteger ordinal and missing inventory held',()=>{
 const f=fixture(page),d=f.documents[0],p=f.pages.slice(0,3);
 let x=execute(page,{...f,documents:[d],pages:[p[0],{...p[1],exportPosition:1},p[2]]});assert.deepEqual(x.results[0].duplicateExportPositions,[1]);assert.deepEqual(x.results[0].missingExportPositions,[2]);assert.equal(x.results[0].route,'held');
 x=execute(page,{...f,documents:[d],pages:[p[0],{...p[1],evidenceRef:p[0].evidenceRef},p[2]]});assert.equal(x.results[0].invalid.length,2);
 x=execute(page,{...f,documents:[d],pages:[{...p[0],sourceOrdinal:1.5}]});assert.equal(x.results[0].route,'held');
 x=execute(page,{...f,documents:[d],pages:[]});assert.deepEqual(x.results[0].missingSourceOrdinals,[1,2,3]);
});
test('scan field exact empty vs unknown, mismatch and missing required admin field, optional excluded',()=>{
 const x=execute(index);assert.deepEqual(routes(x),['recorded_exact_match','recorded_exact_match','value_mismatch','captured_value_unknown','missing_required_field','optional_not_captured']);assert.equal(x.results[1].capturedValue,'');assert.equal(x.results[3].capturedValue,null);assert.equal(x.requiredDistinct,5);assert.equal(x.coveragePercent,40);assert.equal(x.ocrPerformed,false);assert.equal(x.filesModified,0);
});
test('scan field exact whitespace/case, duplicate baseline/capture, wrong version, unknown denominator',()=>{
 const f=fixture(index),r=f.expectedFields[0],c=f.capturedFields[0];let x=execute(index,{...f,expectedFields:[r],capturedFields:[{...c,capturedValue:'ALIAS-001 '}]});assert.equal(x.results[0].route,'value_mismatch');
 x=execute(index,{...f,expectedFields:[r,r],capturedFields:[c]});assert.equal(x.requiredDistinct,1);assert.equal(x.matchedDistinct,0);
 x=execute(index,{...f,expectedFields:[r],capturedFields:[c,c]});assert.equal(x.results[0].route,'held');
 x=execute(index,{...f,expectedFields:[r],capturedFields:[{...c,version:'V0'}]});assert.equal(x.results[0].route,'held');
 x=execute(index,{...f,expectedFields:[r],capturedFields:[{...c,status:'unknown',capturedValue:''}]});assert.equal(x.results[0].route,'held');
 assert.equal(execute(index,{...f,expectedFields:[r,{}],capturedFields:[c]}).coveragePercent,null);
 assert.equal(execute(index,{...f,expectedFields:[f.expectedFields[5]],capturedFields:[]}).coveragePercent,null);
});
test('all six reject malformed envelope, invalid cutoff timezone and oversize arrays',()=>{
 for(const s of slugs){const f=fixture(s),code=read(s).nodes[2].parameters.jsCode;assert.throws(()=>evaluate(code,[]),/one JSON envelope/);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);const arr=Object.keys(f).find(k=>Array.isArray(f[k]));assert.throws(()=>execute(s,{...f,[arr]:Array(10001).fill({})}),/10000/);}
});
