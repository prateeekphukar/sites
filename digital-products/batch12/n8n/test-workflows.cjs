const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['recipe-yield-proportion-scale','kitchen-batch-observed-yield-variance','language-scenario-intent-evidence','language-correction-recurrence-check','knitting-swatch-gauge-comparison','knitting-section-row-progress-reconcile'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [scale,yieldCheck,intent,correction,gauge,progress]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('recipe scale independent ratio, zero and retained units, revision and duplicate holds',()=>{
 const x=execute(scale);assert.equal(x.scaleRatio,1.5);assert.deepEqual(routes(x),['recorded_proportion_scaled','recorded_proportion_scaled','recorded_proportion_scaled','held','held']);assert.deepEqual(x.results.map(r=>r.scaledQuantity),[150,0,30,null,null]);assert.deepEqual(x.results.slice(0,3).map(r=>r.unit),['g','g','ml']);assert.equal(x.cookingOrSafetyAdvice,false);
});
test('recipe wrong yield unit/basis, zero base, negative ingredient and duplicate evidence',()=>{
 const f=fixture(scale);for(const targetYield of [{...f.targetYield,unit:'g'},{...f.targetYield,portionBasis:'OTHER'},{...f.targetYield,quantity:0}]){const x=execute(scale,{...f,targetYield});assert.equal(x.scaleRatio,null);assert.ok(x.results.every(r=>r.route==='held'));}
 const z=execute(scale,{...f,baseYield:{...f.baseYield,quantity:0}});assert.equal(z.scaleRatio,null);
 const r=f.ingredients[0],x=execute(scale,{...f,ingredients:[{...r,quantity:-1},{...r,ingredientId:'NEW'}]});assert.ok(x.results.every(r=>r.route==='held'));
});
test('recipe tiny positive output held if rounded zero; genuine zero still retained',()=>{
 const f=fixture(scale),r=f.ingredients[0],x=execute(scale,{...f,targetYield:{...f.targetYield,quantity:0.000000001},ingredients:[{...r,quantity:1},{...r,ingredientId:'ZERO',evidenceRef:'ZERO',quantity:0}]});assert.equal(x.results[0].route,'held');assert.equal(x.results[1].scaledQuantity,0);
});
test('observed batch exact signed variances, true zero and missing/wrong unit',()=>{
 const x=execute(yieldCheck);assert.deepEqual(routes(x),['recorded_below_plan','recorded_below_plan','recorded_above_plan','held','held']);assert.deepEqual(x.results.map(r=>r.signedVariance),[-1,-8,1,null,null]);assert.deepEqual(x.results.map(r=>r.actualToPlanPercent),[90,0,120,null,null]);assert.equal(x.foodSafetyAssessed,false);
});
test('observed batch duplicate, wrong revision, future cutoff and zero planned hold',()=>{
 const f=fixture(yieldCheck),p=f.plans[0],o=f.observations[0];let x=execute(yieldCheck,{...f,plans:[p],observations:[o,o]});assert.equal(x.results[0].route,'held');
 for(const obs of [{...o,revision:'V0'},{...o,observedAt:'2027-01-31T17:31+05:30'},{...o,actualQty:-1}]){x=execute(yieldCheck,{...f,plans:[p],observations:[obs]});assert.equal(x.results[0].route,'held');}
 x=execute(yieldCheck,{...f,plans:[{...p,plannedQty:0}],observations:[o]});assert.equal(x.results[0].actualToPlanPercent,null);
 x=execute(yieldCheck,{...f,plans:[p],observations:[{...o,actualQty:10,observedAt:'2027-01-31T17:30+05:30'}]});assert.equal(x.results[0].route,'recorded_exact');
});
test('intent required denominator includes held and missing, explicit outcome statuses',()=>{
 const x=execute(intent);assert.deepEqual(routes(x),['recorded_demonstrated','recorded_not_demonstrated','recorded_unassessed','missing_evidence','held']);assert.equal(x.requiredDistinct,5);assert.equal(x.demonstratedDistinct,1);assert.equal(x.demonstratedCoveragePercent,20);assert.equal(x.proficiencyCertified,false);
});
test('intent duplicate requirement/evidence, wrong attempt and missing identity prevent inflated coverage',()=>{
 const f=fixture(intent),n=f.requiredIntents[0],e=f.evidence[0];let x=execute(intent,{...f,requiredIntents:[n,n],evidence:[e]});assert.equal(x.requiredDistinct,1);assert.equal(x.demonstratedDistinct,0);assert.equal(x.results[0].route,'held');
 x=execute(intent,{...f,requiredIntents:[n],evidence:[e,{...e,evidenceId:'REPEAT',evidenceRef:'REPEAT'}]});assert.equal(x.results[0].route,'held');
 x=execute(intent,{...f,requiredIntents:[n],evidence:[{...e,attemptId:'WRONG'}]});assert.equal(x.results[0].route,'held');
 x=execute(intent,{...f,requiredIntents:[n,{}],evidence:[e]});assert.equal(x.demonstratedCoveragePercent,null);
 assert.equal(execute(intent,{...f,requiredIntents:[],evidence:[]}).demonstratedCoveragePercent,null);
});
test('correction later independent context recurrence ratio, no followup and replay held',()=>{
 const x=execute(correction);assert.deepEqual(routes(x),['recorded_followups','no_followup_evidence','held']);assert.equal(x.results[0].assessedContextCount,2);assert.equal(x.results[0].recurrences,1);assert.equal(x.results[0].recurrencePercent,50);assert.equal(x.results[1].recurrencePercent,null);assert.equal(x.results[2].recurrencePercent,null);assert.equal(x.languageSkillCertified,false);
});
test('correction same instant, reused baseline evidence, conflicting duplicate context or unverified baseline held',()=>{
 const f=fixture(correction),b=f.baseline[0],c=f.checks[0];
 for(const v of [{...c,observedAt:'2027-01-20T14:30+05:30'},{...c,evidenceRef:b.evidenceRef},{...c,baselineId:'OTHER'},{...c,observedAt:'2027-02-01T00:00Z'}]){let x=execute(correction,{...f,baseline:[b],checks:[v]});assert.equal(x.results[0].route,'held');}
 let x=execute(correction,{...f,baseline:[b],checks:[c,{...c,checkId:'OTHER',evidenceRef:'OTHER',outcome:'corrected'}]});assert.equal(x.results[0].route,'held');
 x=execute(correction,{...f,baseline:[{...b,verified:false}],checks:[c]});assert.equal(x.results[0].recurrencePercent,null);
 x=execute(correction,{...f,baseline:[b],checks:[{...c,outcome:'unassessed'}]});assert.equal(x.results[0].recurrencePercent,null);
});
test('gauge normalized independently to reference span; signed deviations and invalid unit/zero span',()=>{
 const x=execute(gauge);assert.deepEqual(routes(x),['recorded_within_tolerances','recorded_deviation','held','held']);assert.deepEqual([x.results[0].normalizedStitches,x.results[0].normalizedRows],[20,28]);assert.deepEqual([x.results[1].signedStitchDeviation,x.results[1].signedRowDeviation],[2,-2]);assert.equal(x.fitOrNeedleAdvice,false);
});
test('gauge unequal spans normalized separately, inclusive tolerance, version/duplicate holds',()=>{
 const f=fixture(gauge),t=f.targets[0],s=f.swatches[0];let x=execute(gauge,{...f,targets:[t],swatches:[{...s,stitches:21,stitchMeasuredSpan:10,rows:14,rowMeasuredSpan:5}]});assert.equal(x.results[0].signedStitchDeviation,1);assert.equal(x.results[0].signedRowDeviation,0);assert.equal(x.results[0].route,'recorded_within_tolerances');
 x=execute(gauge,{...f,targets:[t],swatches:[{...s,version:'V0'}]});assert.equal(x.results[0].route,'held');
 x=execute(gauge,{...f,targets:[t],swatches:[s,s]});assert.equal(x.results[0].normalizedRows,null);
});
test('row intervals adjacency, gaps, explicit zero, unknown, overlap and version holds',()=>{
 const x=execute(progress);assert.deepEqual(routes(x),['recorded_section_complete','recorded_partial_progress','recorded_zero_progress','unknown_progress','held','held']);assert.deepEqual(x.results.map(r=>r.progressPercent),[100,60,0,null,null,null]);assert.deepEqual(x.results[1].gaps,[{firstRow:4,lastRow:5},{firstRow:9,lastRow:10}]);assert.equal(x.patternInstructionsGenerated,false);
});
test('row out of bounds, duplicate range IDs, unknown cannot carry ranges, future evidence and invalid denominator',()=>{
 const f=fixture(progress),s=f.sections[0],r=f.reports[0];let x=execute(progress,{...f,sections:[s],reports:[{...r,completedRanges:[{rangeId:'R',firstRow:1,lastRow:11}]}]});assert.equal(x.results[0].route,'held');
 x=execute(progress,{...f,sections:[s],reports:[{...r,completedRanges:[{rangeId:'R',firstRow:1,lastRow:5},{rangeId:'R',firstRow:6,lastRow:10}]}]});assert.equal(x.results[0].route,'held');
 x=execute(progress,{...f,sections:[s],reports:[{...r,status:'unknown'}]});assert.equal(x.results[0].route,'held');
 x=execute(progress,{...f,sections:[s],reports:[{...r,observedAt:'2027-02-01T00:00Z'}]});assert.equal(x.results[0].route,'held');
 x=execute(progress,{...f,sections:[{...s,lastRow:0}],reports:[r]});assert.equal(x.results[0].requiredRows,null);assert.equal(x.results[0].progressPercent,null);
 x=execute(progress,{...f,sections:[s],reports:[]});assert.equal(x.results[0].route,'unknown_progress');assert.equal(x.results[0].completedRows,null);
});
test('all six reject malformed envelope, invalid cutoff timezone and oversize arrays',()=>{
 for(const s of slugs){const f=fixture(s),code=read(s).nodes[2].parameters.jsCode;assert.throws(()=>evaluate(code,[]),/one JSON envelope/);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);const arr=Object.keys(f).find(k=>Array.isArray(f[k]));assert.throws(()=>execute(s,{...f,[arr]:Array(10001).fill({})}),/10000/);}
});
