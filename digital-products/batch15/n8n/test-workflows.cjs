const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['event-seating-pair-constraint-audit','event-confirmed-meal-count-reconcile','peer-review-pair-allocation-coverage','peer-review-assignment-submission-reconcile','software-named-seat-entitlement-audit','software-seat-release-evidence-reconcile'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [seating,meals,allocation,submission,entitlement,release]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('seating declared unordered pairs including missing guest admin and contradictory rule',()=>{
 const x=execute(seating);assert.deepEqual(routes(x),['recorded_constraint_met','recorded_constraint_violation','nonattending_pair_excluded','held','held']);assert.equal(x.distinctPairs,5);assert.equal(x.applicableOrHeldPairs,4);assert.equal(x.metCoveragePercent,25);assert.equal(x.seatingAssignmentsMade,0);
});
test('seating missing rule admin alias held in denominator, missing logical pair blanks ratio, nonattending separate',()=>{
 const f=fixture(seating),r=f.rules[0];
 let x=execute(seating,{...f,rules:[{...r,ruleId:null}]});assert.equal(x.distinctPairs,1);assert.equal(x.metPairs,0);assert.equal(x.metCoveragePercent,0);assert.equal(x.results[0].route,'held');
 x=execute(seating,{...f,rules:[{...r,guestA:null}]});assert.equal(x.metCoveragePercent,null);
 x=execute(seating,{...f,rules:[f.rules[2]]});assert.equal(x.metCoveragePercent,null);
 x=execute(seating,{...f,rules:[r],guests:[...f.guests,f.guests[0]]});assert.equal(x.results[0].route,'held');
});
test('meal known confirmed quantities, explicit zero order, declined and no meal, missing admin held',()=>{
 const x=execute(meals);assert.deepEqual(routes(x),['recorded_exact_count','recorded_count_mismatch','recorded_exact_count','held']);assert.deepEqual(x.results.map(r=>r.knownExpected),[2,1,0,0]);assert.deepEqual(x.results.map(r=>r.recordedOrder),[2,2,0,1]);assert.equal(x.declinedCount,1);assert.equal(x.explicitNoMealCount,1);assert.equal(x.ordersPlaced+x.foodSafetyAssessed,0);
});
test('meal missing order vs zero, pending choice with unknown category holds all; duplicate/stale/admin alias',()=>{
 const f=fixture(meals);let x=execute(meals,{...f,orders:f.orders.filter(r=>r.menuKey!=='OPTION-C')});assert.equal(x.results[2].recordedOrder,null);assert.equal(x.results[2].route,'held');
 x=execute(meals,{...f,guests:[...f.guests,{...f.guests[0],guestAlias:'NEW',guestRowId:'NEW',menuKey:null,choiceStatus:'pending',status:'attending'}]});assert.ok(x.results.every(r=>r.route==='held'));
 x=execute(meals,{...f,orders:[...f.orders,f.orders[0]]});assert.equal(x.results[0].route,'held');
 x=execute(meals,{...f,orders:[{...f.orders[0],version:'V0'},...f.orders.slice(1)]});assert.equal(x.results[0].route,'held');
 x=execute(meals,{...f,orders:[{...f.orders[0],orderRowId:null},...f.orders.slice(1)]});assert.equal(x.results[0].route,'held');
});
test('allocation directed quota known admin-missing subject retained, self and group exclusion',()=>{
 const x=execute(allocation);assert.deepEqual(routes(x),['recorded_valid_pair','recorded_valid_pair','held','held','held']);assert.equal(x.requiredIncoming,4);assert.equal(x.requiredOutgoing,4);assert.equal(x.incomingCoveragePercent,50);assert.equal(x.outgoingCoveragePercent,50);assert.equal(x.members[3].route,'held_member');assert.equal(x.assignmentsCreated+x.gradesAssigned,0);
});
test('allocation duplicate directed pairs and missing admin pair ID hold, unknown logical subject null denominator',()=>{
 const f=fixture(allocation),p=f.pairs[0];let x=execute(allocation,{...f,pairs:[p,p]});assert.equal(x.results[0].route,'held');assert.equal(x.coveredOutgoing,0);
 x=execute(allocation,{...f,pairs:[{...p,pairId:null}]});assert.equal(x.results[0].route,'held');
 x=execute(allocation,{...f,roster:[...f.roster,{...f.roster[0],memberAlias:null}],pairs:[p]});assert.equal(x.outgoingCoveragePercent,null);
 x=execute(allocation,{...f,roster:f.roster.map(r=>({...r,requiredIncoming:0,requiredOutgoing:0})),pairs:[]});assert.equal(x.outgoingCoveragePercent,null);
});
test('allocation declared exclusion off permits eligible same group, overquota capped in aggregate',()=>{
 const f=fixture(allocation);let x=execute(allocation,{...f,scope:{...f.scope,excludeSameGroup:false},pairs:[f.pairs[0],{...f.pairs[0],pairId:'NEW',authorAlias:'C',evidenceRef:'NEW'}]});assert.ok(x.results.every(r=>r.route==='recorded_valid_pair'));assert.equal(x.members[0].validOutgoing,2);assert.equal(x.coveredOutgoing,1);assert.equal(x.members[0].route,'quota_under_or_over');
});
test('submission on-time, late, missing, admin alias and draft held; all logical expected in denominator',()=>{
 const x=execute(submission);assert.deepEqual(routes(x),['recorded_on_time_receipt','recorded_late_receipt','missing_feedback_evidence','held','held']);assert.equal(x.requiredDistinct,5);assert.equal(x.onTimeRecorded,1);assert.equal(x.onTimeCoveragePercent,20);assert.equal(x.gradesAssigned+x.contactsMade,0);
});
test('submission exact deadline UTC equivalent, duplicate receipt and wrong version, unknown logical pair null',()=>{
 const f=fixture(submission),e=f.expectedPairs[0],r=f.receipts[0];let x=execute(submission,{...f,expectedPairs:[e],receipts:[{...r,receivedAt:'2027-01-25T14:30+05:30'}]});assert.equal(x.onTimeCoveragePercent,100);
 x=execute(submission,{...f,expectedPairs:[e],receipts:[r,r]});assert.equal(x.results[0].route,'held');
 x=execute(submission,{...f,expectedPairs:[e],receipts:[{...r,version:'V0'}]});assert.equal(x.results[0].route,'held');
 x=execute(submission,{...f,expectedPairs:[e,{...e,pairKey:null}],receipts:[r]});assert.equal(x.onTimeCoveragePercent,null);
});
test('entitlement active only, known overage and pending free null, true zero allowance',()=>{
 const x=execute(entitlement);assert.deepEqual(routes(x),['recorded_over_allowance','held_scope','recorded_within_allowance']);assert.deepEqual(x.results.map(r=>r.knownValidActiveSeats),[2,1,0]);assert.deepEqual(x.results.map(r=>r.recordedFreeSeats),[0,null,0]);assert.equal(x.results[0].knownOverageLowerBound,1);assert.equal(x.licensesChanged+x.accountsAccessed,0);
});
test('entitlement duplicate active account, duplicate seat ID, missing admin entitlement, unknown plan alias',()=>{
 const f=fixture(entitlement),s=f.seats[0];let x=execute(entitlement,{...f,seats:[s,{...s,seatAlias:'NEW',evidenceRef:'NEW'}]});assert.equal(x.results[0].knownValidActiveSeats,0);assert.equal(x.results[0].recordedFreeSeats,null);
 x=execute(entitlement,{...f,seats:[s,{...s,planAlias:'PLAN-B',userAlias:'OTHER',evidenceRef:'NEW'}]});assert.equal(x.results[0].recordedFreeSeats,null);assert.equal(x.results[1].recordedFreeSeats,null);
 x=execute(entitlement,{...f,plans:[{...f.plans[0],planRowId:null},...f.plans.slice(1)],seats:[s]});assert.equal(x.results[0].approvedAllowance,1);assert.equal(x.results[0].recordedFreeSeats,null);
 x=execute(entitlement,{...f,seats:[...f.seats,{...s,planAlias:null,seatAlias:'UNKNOWN',evidenceRef:'NEW'}]});assert.ok(x.results.every(r=>r.recordedFreeSeats===null));
});
test('entitlement zero allowance positive active is overage, unknown plan cannot claim entitlement',()=>{
 const f=fixture(entitlement),s=f.seats[0];let x=execute(entitlement,{...f,plans:[f.plans[2]],seats:[{...s,planAlias:'PLAN-C'}]});assert.equal(x.results[0].knownOverageLowerBound,1);assert.equal(x.results[0].route,'recorded_over_allowance');
 x=execute(entitlement,{...f,seats:[{...s,planAlias:'UNKNOWN'}]});assert.equal(x.results.at(-1).approvedAllowance,null);assert.equal(x.results.at(-1).recordedFreeSeats,null);
});
test('release complete, pending, active contrary, known admin missing, late and missing',()=>{
 const x=execute(release);assert.deepEqual(routes(x),['recorded_release_evidence_complete','requested_or_pending_only','contrary_active_observation','held','late_record_outside_window','missing_release_evidence']);assert.equal(x.requiredDistinct,6);assert.equal(x.recordedComplete,1);assert.ok(Math.abs(x.completionPercent-100/6)<1e-10);assert.equal(x.accountsChanged+x.licenseChangesMade,0);
});
test('release early/future/wrong person/plan/version and duplicate evidence cannot complete',()=>{
 const f=fixture(release),r=f.requirements[0],e=f.evidence[0];
 let x=execute(release,{...f,requirements:[r],evidence:[{...e,observedAt:'2027-01-19T09:00Z'}]});assert.equal(x.results[0].route,'early_record_outside_window');
 for(const v of [{...e,observedAt:'2027-02-01T09:00Z'},{...e,userAlias:'WRONG'},{...e,planAlias:'WRONG'},{...e,version:'V0'}]){x=execute(release,{...f,requirements:[r],evidence:[v]});assert.equal(x.results[0].route,'held');}
 x=execute(release,{...f,requirements:[r],evidence:[e,e]});assert.equal(x.results[0].route,'held');
 x=execute(release,{...f,requirements:[r],evidence:[{...e,observedAt:'2027-01-25T14:30+05:30'}]});assert.equal(x.completionPercent,100);
});
test('release missing required admin known logical pair retained, unknown logical subject blanks and no denominator',()=>{
 const f=fixture(release),r=f.requirements[0],e=f.evidence[0];let x=execute(release,{...f,requirements:[{...r,requirementId:null}],evidence:[e]});assert.equal(x.requiredDistinct,1);assert.equal(x.completionPercent,0);
 x=execute(release,{...f,requirements:[{...r,userAlias:null}],evidence:[e]});assert.equal(x.completionPercent,null);
 assert.equal(execute(release,{...f,requirements:[],evidence:[]}).completionPercent,null);
});
test('all six reject malformed envelope, invalid cutoff timezone and oversize arrays',()=>{
 for(const s of slugs){const f=fixture(s),code=read(s).nodes[2].parameters.jsCode;assert.throws(()=>evaluate(code,[]),/one JSON envelope/);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);const arr=Object.keys(f).find(k=>Array.isArray(f[k]));assert.throws(()=>execute(s,{...f,[arr]:Array(10001).fill({})}),/10000/);}
});
