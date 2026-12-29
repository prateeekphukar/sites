const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['product-photo-shot-variant-coverage','photo-selected-export-variant-reconcile','subtitle-cue-interval-conflict-audit','subtitle-localization-cue-mapping-coverage','print-raster-effective-density-check','print-page-trim-bleed-margin-reconcile'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [shots,exportsCheck,interval,mapping,density,trim]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('shot composite coverage, recycled asset hold, wrong version, missing and optional denominator',()=>{
 const x=execute(shots);assert.deepEqual(routes(x),['held','held','missing_required_capture','optional_not_captured','held']);assert.equal(x.requiredDistinct,4);assert.equal(x.requiredMatched,0);assert.equal(x.requiredCoveragePercent,0);assert.equal(x.imagesInspected,false);assert.equal(x.assetsModified,0);
});
test('shot exact metadata positive, optional absent and duplicate composite count once',()=>{
 const f=fixture(shots),r=f.requiredShots[0],c=f.captures[0];let x=execute(shots,{...f,requiredShots:[r,f.requiredShots[3]],captures:[c]});assert.equal(x.requiredCoveragePercent,100);assert.equal(x.reviewRequired,false);
 x=execute(shots,{...f,requiredShots:[r,{...r,shotId:'OTHER',requirementRef:'OTHER'}],captures:[c]});assert.equal(x.requiredDistinct,1);assert.equal(x.requiredMatched,0);assert.ok(x.results.every(r=>r.route==='held'||r.route==='missing_required_capture'));
 x=execute(shots,{...f,requiredShots:[r,{...r,shotId:'OTHER',required:false}],captures:[c]});assert.equal(x.requiredCoveragePercent,null);
});
test('shot reused evidence, mismatched version/angle and empty or unresolved required denominator',()=>{
 const f=fixture(shots),r=f.requiredShots[0],c=f.captures[0];
 for(const capture of [{...c,angleKey:'OTHER'},{...c,version:'V0'},{...c,capturedAt:'2027-02-01T00:00Z'}])assert.equal(execute(shots,{...f,requiredShots:[r],captures:[capture]}).results[0].route,'held');
 assert.equal(execute(shots,{...f,requiredShots:[r],captures:[c,c]}).requiredMatched,0);
 assert.equal(execute(shots,{...f,requiredShots:[f.requiredShots[3]],captures:[]}).requiredCoveragePercent,null);
 assert.equal(execute(shots,{...f,requiredShots:[r,{}],captures:[c]}).requiredCoveragePercent,null);
});
test('export exact required rendition, dimensions mismatch, missing, stale, unexpected',()=>{
 const x=execute(exportsCheck);assert.deepEqual(routes(x),['recorded_exact_metadata','rendition_metadata_mismatch','missing_export','held','held']);assert.equal(x.coveragePercent,25);assert.equal(x.filesInspected,false);assert.equal(x.filesModified,0);
});
test('export duplicate records, approval chronology and wrong format, exact cutoff',()=>{
 const f=fixture(exportsCheck),r=f.requiredRenditions[0],e=f.observedExports[0];let x=execute(exportsCheck,{...f,requiredRenditions:[r],observedExports:[e,e]});assert.equal(x.results[0].route,'held');
 x=execute(exportsCheck,{...f,requiredRenditions:[r],observedExports:[{...e,observedAt:'2027-01-19T09:00Z'}]});assert.equal(x.results[0].route,'held');
 x=execute(exportsCheck,{...f,requiredRenditions:[r],observedExports:[{...e,format:'JPEG'}]});assert.equal(x.results[0].route,'rendition_metadata_mismatch');
 x=execute(exportsCheck,{...f,requiredRenditions:[r],observedExports:[{...e,observedAt:'2027-01-31T17:30+05:30'}]});assert.equal(x.coveragePercent,100);
 assert.equal(execute(exportsCheck,{...f,requiredRenditions:[],observedExports:[]}).coveragePercent,null);
});
test('interval all nested overlap pairs and adjacency, invalid zero and out of bounds',()=>{
 const x=execute(interval),r=x.results[0];assert.equal(r.validCueCount,4);assert.equal(r.held.length,2);assert.equal(r.route,'held_scope');assert.deepEqual(r.overlapPairs,[{cueA:'A',cueB:'B',overlapStartMs:1000,overlapEndMs:2000},{cueA:'A',cueB:'C',overlapStartMs:1500,overlapEndMs:3000},{cueA:'B',cueB:'C',overlapStartMs:1500,overlapEndMs:2000}]);assert.equal(r.overlappingCueCount,3);assert.equal(x.audioSyncVerified,false);
});
test('interval valid touching endpoints, nested same starts, duplicate IDs/version and empty track',()=>{
 const f=fixture(interval),a=f.cues[0],d=f.cues[3];let x=execute(interval,{...f,cues:[a,d]});assert.equal(x.results[0].route,'no_overlap_in_valid_records');assert.equal(x.results[0].overlapPairs.length,0);
 x=execute(interval,{...f,cues:[a,{...d,startMs:0,endMs:1000}]});assert.equal(x.results[0].overlapPairs.length,1);
 x=execute(interval,{...f,cues:[a,a,{...d,version:'V0'}]});assert.equal(x.results[0].validCueCount,0);assert.equal(x.results[0].held.length,3);
 assert.equal(execute(interval,{...f,cues:[]}).results[0].route,'empty_track_no_assessment');assert.throws(()=>execute(interval,{...f,cues:Array(501).fill(a)}),/500 cue maximum/);
});
test('mapping required coverage, wrong version and orphan target, optional excluded',()=>{
 const x=execute(mapping);assert.deepEqual(routes(x),['recorded_one_to_one','held','missing_required_mapping','optional_unmapped']);assert.deepEqual(x.targetResults.map(t=>t.route),['recorded_mapped_target','held_target_mapping','orphan_target']);assert.equal(x.requiredDistinct,3);assert.equal(x.requiredMapped,1);assert.ok(Math.abs(x.coveragePercent-100/3)<1e-10);assert.equal(x.translationsGenerated,false);
});
test('mapping splits and merges hold both directions, duplicate IDs and no denominator',()=>{
 const f=fixture(mapping),m=f.mappings[0];let x=execute(mapping,{...f,mappings:[m,{...m,mappingId:'OTHER',evidenceRef:'OTHER',targetCueId:'T2'}]});assert.equal(x.results[0].route,'held');assert.ok(x.results[0].reasons.includes('split_or_duplicate_mapping'));
 x=execute(mapping,{...f,mappings:[m,{...m,mappingId:'OTHER',evidenceRef:'OTHER',sourceCueId:'S2'}]});assert.equal(x.results[0].route,'held');assert.equal(x.results[1].route,'held');assert.ok(x.results[0].reasons.includes('merge_or_duplicate_mapping'));
 x=execute(mapping,{...f,sourceCues:[f.sourceCues[0],f.sourceCues[0]],mappings:[m]});assert.equal(x.requiredDistinct,1);assert.equal(x.requiredMapped,0);
 assert.equal(execute(mapping,{...f,sourceCues:[],targetCues:[],mappings:[]}).coveragePercent,null);
});
test('density directional exact inch/mm results and wrong version/zero dimension hold',()=>{
 const x=execute(density);assert.deepEqual(routes(x),['recorded_meets_supplied_threshold','recorded_below_supplied_threshold','held','held']);assert.deepEqual(x.results.map(r=>[r.ppiX,r.ppiY]),[[300,300],[300,240],[null,null],[null,null]]);assert.equal(x.results[1].meetsX,true);assert.equal(x.results[1].meetsY,false);assert.equal(x.printQualityCertified,false);
});
test('density exact rational threshold at 25.4 mm, subthreshold rounded display not pass, invalid unit/duplicate',()=>{
 const f=fixture(density),t=f.targets[0],p=f.placed[0];let x=execute(density,{...f,targets:[t],placed:[{...p,effectivePixelsX:300,effectivePixelsY:300,placedWidth:'25.4',placedHeight:'25.4',unit:'mm'}]});assert.equal(x.results[0].route,'recorded_meets_supplied_threshold');
 x=execute(density,{...f,targets:[t],placed:[{...p,effectivePixelsX:300,effectivePixelsY:300,placedWidth:'25.400001',placedHeight:'25.4',unit:'mm'}]});assert.equal(x.results[0].meetsX,false);assert.equal(x.results[0].meetsY,true);
 x=execute(density,{...f,targets:[t],placed:[{...p,unit:'cm'}]});assert.equal(x.results[0].ppiX,null);
 x=execute(density,{...f,targets:[t],placed:[p,p]});assert.equal(x.results[0].route,'held');
});
test('trim exact all sides, per-side deficits, trim tolerance fail and negative containment',()=>{
 const x=execute(trim);assert.deepEqual(routes(x),['recorded_within_supplied_geometry','bleed_margin_deficit','trim_dimension_mismatch','bleed_does_not_contain_trim','held']);assert.deepEqual(x.results[0].margins,{left:3,right:3,top:3,bottom:3});assert.deepEqual(x.results[1].deficits,{left:1,right:0,top:0,bottom:1});assert.equal(x.results[3].margins.left,-1);assert.equal(x.results[3].deficits.left,4);assert.equal(x.printComplianceCertified,false);
});
test('trim signed translated geometry and exact decimal tolerance inclusive, wrong unit/invalid boxes/duplicate hold',()=>{
 const f=fixture(trim),t=f.targets[0],p=f.observedPages[0];let x=execute(trim,{...f,targets:[t],observedPages:[{...p,trimBox:{left:'-10',top:'-20',right:'90.1',bottom:'130'},bleedBox:{left:'-13',top:'-23',right:'93.1',bottom:'133'}}]});assert.equal(x.results[0].route,'recorded_within_supplied_geometry');
 x=execute(trim,{...f,targets:[t],observedPages:[{...p,unit:'in'}]});assert.equal(x.results[0].route,'held');
 x=execute(trim,{...f,targets:[t],observedPages:[{...p,trimBox:{left:'0',right:'0',top:'0',bottom:'150'}}]});assert.equal(x.results[0].route,'held');
 x=execute(trim,{...f,targets:[t],observedPages:[p,p]});assert.equal(x.results[0].margins,null);
});
test('all six reject malformed envelope, invalid cutoff timezone and oversize arrays',()=>{
 for(const s of slugs){const f=fixture(s),code=read(s).nodes[2].parameters.jsCode;assert.throws(()=>evaluate(code,[]),/one JSON envelope/);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);const arr=Object.keys(f).find(k=>Array.isArray(f[k]));assert.throws(()=>execute(s,{...f,[arr]:Array(10001).fill({})}),/10000/);}
});
test('approved asset with no rendition requirements and invalid mapping scope explicitly need review',()=>{
 const f=fixture(exportsCheck),x=execute(exportsCheck,{...f,requiredRenditions:[],observedExports:[]});assert.equal(x.reviewRequired,true);assert.deepEqual(x.assetsWithoutRendition,['SRC-A']);
 const m=fixture(mapping),y=execute(mapping,{...m,scope:{},sourceCues:[],targetCues:[],mappings:[]});assert.equal(y.reviewRequired,true);assert.equal(y.coveragePercent,null);
});
