const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['music-practice-tempo-condition-evidence','music-recital-running-order-duration-audit','podcast-chapter-marker-version-audit','podcast-platform-release-field-reconcile','tabletop-play-session-record-reconcile','tabletop-round-score-total-evidence'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [tempo,order,chapter,release,play,score]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('tempo numeric thresholds same context, quality failure, explicit zero and held',()=>{
 const x=execute(tempo);assert.deepEqual(routes(x),['matched','not_met','held','held','held']);assert.equal(x.requiredAttempts,5);assert.equal(x.targetCoverage,20);assert.equal(x.results[0].practiceMinutes,0);assert.equal(x.results[2].observedBpm,null);
});
test('tempo missing minutes distinct zero, wrong revision/context/unit, duplicate and missing admin/identity',()=>{
 const f=fixture(tempo),t=f.targets[0],r=f.attempts[0];
 for(const attempts of [[r,r],[{...r,practiceMinutes:null}],[{...r,qualityScore:null}],[{...r,observedBpm:0}],[{...r,exerciseRevision:'R0'}],[{...r,beatUnitAlias:'OTHER'}],[{...r,contextAlias:'OTHER'}],[{...r,attemptId:null}]])assert.equal(execute(tempo,{...f,targets:[t],attempts}).results[0].route,'held');
 let x=execute(tempo,{...f,targets:[{...t,targetRowId:null}],attempts:[r]});assert.equal(x.requiredAttempts,1);assert.equal(x.targetCoverage,0);
 x=execute(tempo,{...f,targets:[{...t,attemptKey:null}],attempts:[r]});assert.equal(x.targetCoverage,null);assert.equal(x.unclassifiedHeld,2);
 x=execute(tempo,{...f,targets:[],attempts:[]});assert.equal(x.targetCoverage,null);assert.equal(x.reviewRequired,true);
});
test('order observed positions swapped yet full numeric duration comparable, zero transition',()=>{
 const x=execute(order);assert.deepEqual(routes(x),['exception','exception','complete']);assert.equal(x.comparableSlots,3);assert.equal(x.plannedTotalSeconds,630);assert.equal(x.observedTotalSeconds,635);assert.equal(x.difference,5);assert.equal(x.observedWindowBalance,265);
});
test('order missing/duplicate/wrong revision or missing admin holds aggregate, explicit zero total valid',()=>{
 const f=fixture(order),p=f.expectedSlots[0],r={...f.observedSlots[0],position:1};
 for(const observedSlots of [[],[r,r],[{...r,transitionSeconds:null}],[{...r,version:'V0'}],[{...r,observationId:null}],[{...r,position:2}]]){const x=execute(order,{...f,expectedSlots:[p],observedSlots});assert.equal(x.results[0].route,'held');assert.equal(x.observedTotalSeconds,null);}
 let x=execute(order,{...f,expectedSlots:[{...p,slotRowId:null}],observedSlots:[r]});assert.equal(x.requiredSlots,1);assert.equal(x.plannedTotalSeconds,null);
 x=execute(order,{...f,expectedSlots:[{...p,durationSeconds:0,transitionSeconds:0}],observedSlots:[{...r,durationSeconds:0,transitionSeconds:0}]});assert.equal(x.observedTotalSeconds,0);assert.equal(x.difference,0);
 x=execute(order,{...f,expectedSlots:[p],observedSlots:[r,{...r,slotKey:null,observationId:'NEW',evidenceRef:'NEW'}]});assert.equal(x.unclassifiedHeld,1);assert.equal(x.observedTotalSeconds,null);
});
test('chapter explicit first zero, minimum spacing conflict, stale and admin missing',()=>{
 const x=execute(chapter);assert.deepEqual(routes(x),['complete','held','held','held','held']);assert.equal(x.results[0].startMs,0);assert.equal(x.markerCoverage,20);assert.equal(x.requiredChapters,5);assert.equal(x.declaredSequenceVerified,false);
});
test('chapter duplicate equal starts and nonzero first, exact end invalid, optional spacing, missing admin',()=>{
 const f=fixture(chapter),e=f.expectedChapters[0],m=f.markers[0];
 for(const markers of [[m,m],[{...m,startMs:1}],[{...m,startMs:100000}],[{...m,startMs:null}],[{...m,markerId:null}]])assert.equal(execute(chapter,{...f,expectedChapters:[e],markers}).results[0].route,'held');
 let x=execute(chapter,{...f,expectedChapters:f.expectedChapters.slice(0,2),markers:[m,{...f.markers[1],startMs:0}]});assert.deepEqual(routes(x),['held','held']);
 x=execute(chapter,{...f,scope:{...f.scope,minSpacingMs:null},expectedChapters:f.expectedChapters.slice(0,3),markers:f.markers.slice(0,3)});assert.equal(x.declaredSequenceVerified,true);
 x=execute(chapter,{...f,expectedChapters:[{...e,chapterRowId:null}],markers:[m]});assert.equal(x.requiredChapters,1);assert.equal(x.markerCoverage,0);
 x=execute(chapter,{...f,expectedChapters:[{...e,chapterKey:null}],markers:[m]});assert.equal(x.markerCoverage,null);
});
test('release explicit not published distinct from missing, mismatched state, held admin',()=>{
 const x=execute(release);assert.deepEqual(routes(x),['exact','mismatch','exact','held','held']);assert.equal(x.requiredPlatforms,5);assert.equal(x.exactCoverage,40);assert.deepEqual(x.results[1].mismatches,['releaseState']);assert.equal(x.results[2].observedState,'not_published');assert.equal(x.results[4].observedState,null);
});
test('release duplicate, missing state, stale revision, unknown platform records and zero episode number',()=>{
 const f=fixture(release),e=f.expectedPlatforms[0],r=f.platformRecords[0];
 for(const platformRecords of [[r,r],[{...r,releaseState:null}],[{...r,finalRevision:'R1'}],[{...r,recordId:null}],[{...r,durationMs:0}]])assert.equal(execute(release,{...f,expectedPlatforms:[e],platformRecords}).results[0].route,'held');
 let x=execute(release,{...f,expectedPlatforms:[{...e,episodeNumber:0}],platformRecords:[{...r,episodeNumber:0}]});assert.equal(x.exactCoverage,100);
 x=execute(release,{...f,expectedPlatforms:[{...e,platformKey:null}],platformRecords:[r]});assert.equal(x.exactCoverage,null);assert.equal(x.unclassifiedHeld,2);
});
test('play distinct aliases, explicit absence, zero duration, incomplete count comparison',()=>{
 const x=execute(play);assert.deepEqual(routes(x),['complete','absent','held','held']);assert.equal(x.knownParticipated,1);assert.equal(x.requiredParticipants,4);assert.equal(x.participationCoverage,25);assert.equal(x.sessionDurationMinutes,0);assert.equal(x.countDifference,null);assert.equal(x.unclassifiedHeld,1);
});
test('play duplicate/mixed edition, missing duration vs zero, complete distinct count difference',()=>{
 const f=fixture(play),q=f.expectedParticipants[0],r=f.participation[0],s=f.sessionRecords[0];
 for(const participation of [[r,r],[{...r,editionAlias:'OTHER'}],[{...r,recordId:null}],[{...r,status:null}]])assert.equal(execute(play,{...f,expectedParticipants:[q],participation}).results[0].route,'held');
 let x=execute(play,{...f,expectedParticipants:[q],participation:[r],sessionRecords:[{...s,durationMinutes:null}]});assert.equal(x.sessionDurationMinutes,null);assert.equal(x.countDifference,null);assert.equal(x.reviewRequired,true);
 x=execute(play,{...f,expectedParticipants:[q],participation:[r],sessionRecords:[{...s,reportedParticipantCount:2}]});assert.equal(x.countDifference,-1);
 x=execute(play,{...f,expectedParticipants:[q],participation:[r],sessionRecords:[s]});assert.equal(x.countDifference,0);assert.equal(x.reviewRequired,false);
 x=execute(play,{...f,expectedParticipants:[{...q,participantAlias:null}],participation:[r]});assert.equal(x.participationCoverage,null);
});
test('score signed points exact, mismatch, zero recorded and missing round held',()=>{
 const x=execute(score);assert.deepEqual(routes(x),['exact','mismatch','held']);assert.deepEqual(x.results.map(r=>r.observedSum),[7,5,null]);assert.deepEqual(x.results.map(r=>r.difference),[0,1,null]);assert.deepEqual(x.results.map(r=>r.requiredRounds),[3,1,2]);assert.deepEqual(x.results.map(r=>r.verifiedRounds),[3,1,1]);
});
test('score duplicate/mixed/extra and malformed evidence, missing total admin remains known rounds',()=>{
 const f=fixture(score),t=f.reportedTotals[0],rs=f.roundRecords.slice(0,3);
 for(const roundRecords of [[...rs,rs[0]],[...rs.slice(0,2),{...rs[2],points:null}],[...rs.slice(0,2),{...rs[2],version:'V0'}],[...rs.slice(0,2),{...rs[2],roundRecordId:null}],[...rs,{...rs[0],roundRecordId:'NEW',evidenceRef:'NEW',roundKey:'EXTRA'}]]){const x=execute(score,{...f,reportedTotals:[t],roundRecords});assert.equal(x.results[0].route,'held');assert.equal(x.results[0].difference,null);}
 let x=execute(score,{...f,reportedTotals:[{...t,totalRowId:null}],roundRecords:rs});assert.equal(x.results[0].requiredRounds,3);assert.equal(x.results[0].route,'held');
 x=execute(score,{...f,reportedTotals:[{...t,expectedRounds:['R3'],reportedTotal:0}],roundRecords:[rs[2]]});assert.equal(x.results[0].observedSum,0);assert.equal(x.results[0].difference,0);
 x=execute(score,{...f,reportedTotals:[{...t,participantAlias:null}],roundRecords:rs});assert.equal(x.unclassifiedHeld,2);
});
test('all strict cutoff, same offset instant and malformed envelope',()=>{
 for(const s of slugs){const f=fixture(s);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);assert.throws(()=>execute(s,{...f,cutoff:'2027-02-30T12:00Z'}),/cutoff/);assert.equal(execute(s,{...f,cutoff:'2027-01-31T17:30+05:30'}).cutoff,'2027-01-31T12:00Z');assert.throws(()=>evaluate(read(s).nodes[2].parameters.jsCode,[]),/envelope/);}
});
