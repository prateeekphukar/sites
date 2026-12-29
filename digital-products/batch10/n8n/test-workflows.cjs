const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['report-source-freshness-cutoff-gate','report-required-partition-coverage','controlled-document-distribution-acknowledgement','superseded-document-copy-retrieval-audit','membership-dues-evidence-allocation','membership-roster-effective-status-reconcile'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [fresh,part,ack,retrieval,dues,roster]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('freshness threshold, stale, latest failed, optional, absent',()=>{
 const x=execute(fresh);assert.deepEqual(routes(x),['fresh_at_cutoff','stale_at_cutoff','held','fresh_at_cutoff','held']);assert.equal(x.results[0].ageMinutes,60);assert.equal(x.results[1].ageMinutes,61);assert.equal(x.requiredCount,4);assert.equal(x.requiredFresh,1);assert.equal(x.requiredFreshPercent,25);assert.equal(x.optionalCount,1);assert.ok(x.results[2].reasons.includes('latest_run_failed'));assert.equal(x.reportPublished,false);
});
test('freshness future/tied/duplicate/invalid dates and zero required denominator',()=>{
 const f=fixture(fresh),r=f.runs[0];
 const x=execute(fresh,{...f,sources:[f.sources[0]],runs:[r,{...r,runId:'OTHER',evidenceRef:'OTHER',finishedAt:'2027-01-31T11:00Z'},{...r,runId:'FUTURE',evidenceRef:'FUTURE',finishedAt:'2027-01-31T12:01Z'},{...r,runId:'BAD',evidenceRef:'BAD',finishedAt:'2027-02-30T09:00Z'}]});
 assert.equal(x.results[0].route,'held');assert.ok(x.results[0].reasons.includes('ambiguous_latest_run'));assert.ok(x.results[0].reasons.includes('future_run_requires_review'));assert.ok(x.results[0].reasons.includes('invalid_or_duplicate_run_evidence'));
 const y=execute(fresh,{...f,sources:[f.sources[0]],runs:[r,r]});assert.equal(y.results[0].route,'held');
 const z=execute(fresh,{...f,sources:[f.sources[3]],runs:[f.runs[4]]});assert.equal(z.requiredFreshPercent,null);assert.equal(z.reviewRequired,false);
});
test('partition independent coverage, missing, fingerprint, duplicate and unexpected',()=>{
 const x=execute(part);assert.deepEqual(routes(x),['recorded_partition_match','missing_partition','held','held','unexpected_partition']);assert.equal(x.expectedDistinct,4);assert.equal(x.matchedDistinct,1);assert.equal(x.coveragePercent,25);assert.ok(x.results[2].reasons.includes('fingerprint_mismatch'));assert.ok(x.results[3].reasons.includes('duplicate_received_partition'));assert.equal(x.contentTruthVerified,false);
});
test('partition exact timezone-equivalent boundaries; wrong period held, unlinked and zero denominator',()=>{
 const f=fixture(part),a=f.received[0];let x=execute(part,{...f,expected:[f.expected[0]],received:[{...a,periodStart:'2027-01-01T05:30+05:30'}]});assert.equal(x.coveragePercent,100);
 x=execute(part,{...f,expected:[f.expected[0]],received:[{...a,periodEnd:'2027-01-09T00:00Z'},{}]});assert.equal(x.results[0].route,'held');assert.ok(x.results[0].reasons.includes('period_boundary_mismatch'));assert.equal(x.unknown.length,1);
 x=execute(part,{...f,expected:[],received:[]});assert.equal(x.coveragePercent,null);
});
test('partition duplicate expected does not inflate denominator, repeated receipt refs hold both',()=>{
 const f=fixture(part),x=execute(part,{...f,expected:[f.expected[0],f.expected[0],f.expected[2]],received:[f.received[0],{...f.received[1],receiptId:f.received[0].receiptId,fingerprint:'P3'}]});
 assert.equal(x.expectedDistinct,2);assert.equal(x.matchedDistinct,0);assert.ok(x.results.every(r=>r.route==='held'));
});
test('document exact recipient revision acknowledgement and chronology',()=>{
 const x=execute(ack);assert.deepEqual(routes(x),['recorded_exact_acknowledgement','wrong_revision','missing_acknowledgement','held']);assert.equal(x.assignedDistinct,4);assert.equal(x.exactAckDistinct,1);assert.equal(x.ackCoveragePercent,25);assert.equal(x.messagesSent,0);assert.equal(x.readingOrUnderstandingVerified,false);
});
test('document duplicate assignment and acknowledgement held, unexpected recipient and missing cutoff evidence',()=>{
 const f=fixture(ack),r=f.acknowledgements[0];const x=execute(ack,{...f,assignments:[f.assignments[0],f.assignments[0]],acknowledgements:[r,{...r,ackId:'K9',evidenceRef:'E9'},{...r,recipientAlias:'NEW',ackId:'K8',evidenceRef:'E8'}]});
 assert.ok(x.results.every(r=>r.route==='held'));assert.equal(x.assignedDistinct,1);
 const y=execute(ack,{...f,assignments:[f.assignments[0]],acknowledgements:[{...r,receivedAt:'2027-01-07T09:00Z'}]});assert.equal(y.results[0].route,'held');
 const z=execute(ack,{...f,assignments:[],acknowledgements:[]});assert.equal(z.ackCoveragePercent,null);assert.equal(z.reviewRequired,true);
});
test('copy audit recorded withdrawn/replaced, bad replacement, missing, unexpected',()=>{
 const x=execute(retrieval);assert.deepEqual(routes(x),['recorded_withdrawn','recorded_replaced','held','missing_retrieval_record','held']);assert.equal(x.copyRegisterCount,4);assert.equal(x.completedRecords,2);assert.equal(x.knownCopyCoveragePercent,50);assert.equal(x.filesRemoved,0);assert.equal(x.allActualCopiesVerified,false);
});
test('copy explicit superseded list, location mismatch, duplicate receipts, empty denominator',()=>{
 const f=fixture(retrieval),w=f.withdrawals[0],c=f.copies[0];
 const x=execute(retrieval,{...f,copies:[{...c,oldRevision:'R2'}],withdrawals:[{...w,oldRevision:'R2',locationAlias:'OTHER'}]});assert.equal(x.results[0].route,'held');assert.ok(x.results[0].reasons.includes('copy_revision_not_confirmed_superseded'));
 const y=execute(retrieval,{...f,copies:[c],withdrawals:[w,w]});assert.equal(y.results[0].route,'held');assert.ok(y.results[0].reasons.includes('duplicate_withdrawal_evidence'));
 assert.equal(execute(retrieval,{...f,copies:[],withdrawals:[]}).knownCopyCoveragePercent,null);
});
test('dues exact, partial, over, waived, currency conflict, missing',()=>{
 const x=execute(dues);assert.deepEqual(routes(x),['recorded_exact','recorded_partial','recorded_over_obligation','recorded_waived','held','no_confirmed_allocation']);assert.deepEqual(x.results.map(r=>r.allocatedMinor),[1000,400,1200,0,null,0]);assert.equal(x.receiptIssues[0].receiptId,'RC5');assert.ok(x.receiptIssues[0].reasons.includes('allocation_scope_mismatch'));assert.equal(x.chargesInitiated+x.collectionMessagesSent,0);assert.equal(x.memberAccessChanged,false);
});
test('dues duplicate allocations, overallocated receipt, wrong period and waiver conflict hold',()=>{
 const f=fixture(dues),r=f.receipts[0],a=f.allocations[0];let x=execute(dues,{...f,obligations:[f.obligations[0]],receipts:[r],allocations:[a,a]});assert.equal(x.results[0].route,'held');assert.ok(x.receiptIssues[0].reasons.includes('overallocated_receipt'));
 x=execute(dues,{...f,obligations:[f.obligations[0]],receipts:[{...r,period:'FEB-2027'}],allocations:[a]});assert.equal(x.results[0].route,'held');
 x=execute(dues,{...f,obligations:[{...f.obligations[0],status:'waived',amountMinor:0}],receipts:[r],allocations:[a]});assert.equal(x.results[0].route,'held');
});
test('dues legitimate split allocation sums exactly; fractional input rejected; no currency aggregation',()=>{
 const f=fixture(dues),r=f.receipts[0],a=f.allocations[0];let x=execute(dues,{...f,obligations:[f.obligations[0]],receipts:[r],allocations:[{...a,amountMinor:400},{...a,allocationId:'A2',amountMinor:600}]});assert.equal(x.results[0].route,'recorded_exact');assert.equal(x.receiptIssues.length,0);assert.equal(x.reviewRequired,false);
 x=execute(dues,{...f,obligations:[f.obligations[0]],receipts:[r],allocations:[{...a,amountMinor:3.5}]});assert.equal(x.results[0].route,'held');
});
test('roster replay cutoff and transition, future valid event excluded, no action',()=>{
 const x=execute(roster);assert.deepEqual(routes(x),['recorded_status_match','status_mismatch','held','recorded_status_match']);assert.deepEqual(x.results[0].excludedFutureEventIds,['E2']);assert.equal(x.results[1].derivedStatus,'paused');assert.ok(x.results[2].reasons.includes('unsupported_status_transition'));assert.equal(x.matchPercent,50);assert.equal(x.memberAccessChanged,false);assert.equal(x.memberContacted,false);
});
test('roster same-time transitions and duplicate ID hold, missing snapshot exact cutoff, zero denominator',()=>{
 const f=fixture(roster),r=f.roster[0],e=f.events[0];let x=execute(roster,{...f,roster:[r],events:[e,{...e,eventId:'N',evidenceRef:'N',event:'paused',effectiveAt:'2027-01-01T15:30+05:30'}]});assert.equal(x.results[0].route,'held');assert.ok(x.results[0].reasons.includes('ambiguous_simultaneous_transition'));
 x=execute(roster,{...f,roster:[r],events:[e,e]});assert.equal(x.results[0].route,'held');
 x=execute(roster,{...f,roster:[{...r,snapshotAt:'2027-01-31T11:59Z'}],events:[e]});assert.equal(x.results[0].route,'held');
 assert.equal(execute(roster,{...f,roster:[],events:[]}).matchPercent,null);
});
test('all six reject malformed envelope, invalid cutoff timezone and oversize arrays',()=>{
 for(const s of slugs){const f=fixture(s),code=read(s).nodes[2].parameters.jsCode;assert.throws(()=>evaluate(code,[]),/one JSON envelope/);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);const arr=Object.keys(f).find(k=>Array.isArray(f[k]));assert.throws(()=>execute(s,{...f,[arr]:Array(10001).fill({})}),/10000/);}
});
test('unresolved denominator cannot appear as a perfect or zero ratio',()=>{
 const f=fixture(fresh),x=execute(fresh,{...f,sources:[f.sources[0],{...f.sources[0],required:false}],runs:[f.runs[0]]});assert.equal(x.requiredFreshPercent,null);assert.equal(x.unresolvedRequirementCount,1);assert.equal(x.reviewRequired,true);
 const p=fixture(part);assert.equal(execute(part,{...p,expected:[p.expected[0],{}],received:[p.received[0]]}).coveragePercent,null);
 const a=fixture(ack);assert.equal(execute(ack,{...a,assignments:[a.assignments[0],{}],acknowledgements:[a.acknowledgements[0]]}).ackCoveragePercent,null);
 const c=fixture(retrieval);assert.equal(execute(retrieval,{...c,copies:[],withdrawals:[]}).reviewRequired,true);assert.equal(execute(retrieval,{...c,copies:[c.copies[0],{}],withdrawals:[c.withdrawals[0]]}).knownCopyCoveragePercent,null);
 const m=fixture(roster);assert.equal(execute(roster,{...m,roster:[m.roster[0],{}],events:[m.events[0]]}).matchPercent,null);
});
