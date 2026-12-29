const assert=require('node:assert/strict'),test=require('node:test'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const slugs=['consignment-item-custody-state-reconcile','consignment-sale-statement-line-coverage','sewing-fabric-piece-reservation-check','sewing-pattern-piece-cut-count-reconcile','vehicle-trip-odometer-coverage-audit','vehicle-full-fill-interval-fuel-evidence'];
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,s,'workflow.json'),'utf8'));
const evaluate=(code,items)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+code+'\n})()',{$input:{all:()=>items}},{timeout:3000})));
const fixture=s=>evaluate(read(s).nodes[1].parameters.jsCode,[{json:{}}])[0].json;
const execute=(s,f=fixture(s))=>evaluate(read(s).nodes[2].parameters.jsCode,[{json:f}])[0].json;
const routes=x=>x.results.map(r=>r.route), [custody,sale,fabric,cut,odo,fuel]=slugs;
for(const s of slugs)test(s+' inactive exact three-node topology',()=>{
 const w=read(s);assert.equal(w.active,false);assert.equal(w.nodes.length,3);assert.equal(new Set(w.nodes.map(n=>n.id)).size,3);assert.deepEqual(w.nodes.map(n=>n.type),['n8n-nodes-base.manualTrigger','n8n-nodes-base.code','n8n-nodes-base.code']);
 assert.deepEqual(w.nodes.map(n=>n.typeVersion),[1,2,2]);assert.equal(Object.keys(w.connections).length,2);
 for(let i=0;i<3;i++){const n=w.nodes[i];assert.ok(!n.credentials);assert.ok(!n.disabled);if(i){assert.equal(n.parameters.mode,'runOnceForAllItems');assert.equal(n.parameters.language,'javaScript');assert.ok(!/https?:\/\//.test(n.parameters.jsCode));}if(i<2)assert.deepEqual(w.connections[n.name].main,[[{node:w.nodes[i+1].name,type:'main',index:0}]]);}
 assert.ok(!w.connections[w.nodes[2].name]);assert.ok(fixture(s).cutoff);
});
test('custody chronological chain and known admin-held denominator',()=>{
 const x=execute(custody);assert.deepEqual(routes(x),['complete','complete','held','held','missing']);assert.deepEqual(x.results.map(r=>r.state),['held_at_venue','recorded_sold',null,null,'not_intaken']);assert.equal(x.results[0].currentVenue,'VENUE-B');assert.equal(x.results[1].currentVenue,null);assert.equal(x.requiredItems,5);assert.equal(x.documentedCoverage,40);
});
test('custody duplicate event, wrong owner, time/version, invalid terminal reopening and unlinked authority',()=>{
 const f=fixture(custody),a=f.authority[0],r=f.events[0],t=f.events[1];
 for(const events of [[r,r],[r,{...t,observedAt:r.observedAt}],[{...r,ownerAlias:'OTHER'}],[{...r,version:'V0'}],[{...r,toVenue:'OTHER'}],[{...r,observedAt:'2027-01-19T00:00Z'}],[r,{...t,eventType:'returned',toVenue:null},{...t,eventId:'NEW',evidenceRef:'NEW',eventType:'intake',fromVenue:null,toVenue:'VENUE-A',observedAt:'2027-01-25T09:00Z'}]])assert.equal(execute(custody,{...f,authority:[a],events}).results[0].route,'held');
 let x=execute(custody,{...f,authority:[{...a,authorityId:null}],events:[r]});assert.equal(x.requiredItems,1);assert.equal(x.documentedCoverage,0);
 x=execute(custody,{...f,authority:[{...a,itemKey:null}],events:[r]});assert.equal(x.documentedCoverage,null);assert.equal(x.unclassifiedHeld,2);
 x=execute(custody,{...f,authority:[a],events:[{...r,eventType:'intake'}, {...t,eventType:'returned',toVenue:null}]});assert.equal(x.results[0].state,'recorded_returned');
});
test('sale exact, negative signed mismatch, explicit zero and missing/held',()=>{
 const x=execute(sale);assert.deepEqual(routes(x),['exact','mismatch','exact','held','missing']);assert.deepEqual(x.results.map(r=>r.difference),[0,50,0,null,null]);assert.equal(x.requiredSales,5);assert.equal(x.exactCoverage,40);
});
test('sale duplicate line, mismatched currency, stale period and unknown identity',()=>{
 const f=fixture(sale),q=f.expectedSales[0],r=f.statementLines[0];
 for(const rows of [[r,r],[{...r,currency:'EUR'}],[{...r,periodKey:'OTHER'}],[{...r,version:'V0'}],[{...r,amount:null}],[{...r,lineId:null}]])assert.equal(execute(sale,{...f,expectedSales:[q],statementLines:rows}).results[0].route,'held');
 let x=execute(sale,{...f,expectedSales:[{...q,expectedRowId:null}],statementLines:[r]});assert.equal(x.requiredSales,1);assert.equal(x.exactCoverage,0);
 x=execute(sale,{...f,expectedSales:[{...q,saleKey:null}],statementLines:[r]});assert.equal(x.exactCoverage,null);
 x=execute(sale,{...f,expectedSales:[q,{...q,saleKey:'NEW',expectedRowId:'NEW',saleEvidenceRef:'NEW'}],statementLines:[r]});assert.ok(x.results.every(y=>y.route==='held'));
});
test('fabric length sums same unit, width separately, overdraw and wrong unit held',()=>{
 const x=execute(fabric);assert.deepEqual(routes(x),['complete','exception','exception','held']);assert.deepEqual(x.results.map(r=>r.lengthBalance),[30,-10,10,null]);assert.deepEqual(x.results.map(r=>r.widthExceptions),[0,0,1,null]);assert.deepEqual(x.results.map(r=>r.reservedLength),[70,70,10,null]);
});
test('fabric duplicate, wrong version, zero/fractional measure, missing administration or unidentified reservation',()=>{
 const f=fixture(fabric),p=f.pieces[0],r=f.reservations[0];
 for(const rs of [[r,r],[{...r,version:'V0'}],[{...r,reservedLength:0}],[{...r,requiredWidth:1.5}],[{...r,reservationId:null}]]){const x=execute(fabric,{...f,pieces:[p],reservations:rs});assert.equal(x.results[0].route,'held');assert.equal(x.results[0].lengthBalance,null);}
 let x=execute(fabric,{...f,pieces:[{...p,pieceRowId:null}],reservations:[r]});assert.equal(x.results[0].route,'held');
 x=execute(fabric,{...f,pieces:[p],reservations:[{...r,pieceKey:null}]});assert.equal(x.unclassifiedHeld,1);assert.equal(x.reviewRequired,true);
 x=execute(fabric,{...f,pieces:[p],reservations:[]});assert.equal(x.results[0].reservedLength,0);assert.equal(x.results[0].lengthBalance,100);
});
test('cut counts exact, partial, overage held, known missing admin and extra key',()=>{
 const x=execute(cut);assert.deepEqual(routes(x),['complete','missing','held','held']);assert.deepEqual(x.results.map(r=>r.verifiedCutCount),[3,1,null,null]);assert.deepEqual(x.results.map(r=>r.remaining),[0,1,null,null]);assert.equal(x.requiredKeys,4);assert.equal(x.completeCoverage,25);assert.equal(x.unclassifiedHeld,1);
});
test('cut duplicate evidence, wrong view, missing count and unidentified required piece',()=>{
 const f=fixture(cut),q=f.required[0],r=f.cuts[0];
 for(const rows of [[r,r],[{...r,viewAlias:'OTHER'}],[{...r,version:'V0'}],[{...r,cutCount:0}],[{...r,cutId:null}],[{...r,evidenceRef:null}]])assert.equal(execute(cut,{...f,required:[q],cuts:rows}).results[0].route,'held');
 let x=execute(cut,{...f,required:[{...q,requiredRowId:null}],cuts:[r]});assert.equal(x.requiredKeys,1);assert.equal(x.completeCoverage,0);
 x=execute(cut,{...f,required:[{...q,pieceKey:null}],cuts:[r]});assert.equal(x.completeCoverage,null);assert.equal(x.unclassifiedHeld,2);
 x=execute(cut,{...f,required:[q],cuts:[]});assert.equal(x.results[0].verifiedCutCount,0);assert.equal(x.results[0].remaining,3);
});
test('odometer interval union overlap and gap, explicit zero trip and zero span, reversed held',()=>{
 const x=execute(odo);assert.deepEqual(routes(x),['exception','complete','zero_distance','held']);assert.deepEqual(x.results.map(r=>r.coveredDistance),[17,10,0,null]);assert.deepEqual(x.results.map(r=>r.uncoveredDistance),[3,0,0,null]);assert.deepEqual(x.results.map(r=>r.overlapDistance),[2,0,0,null]);assert.deepEqual(x.results.map(r=>r.coverage),[85,100,null,null]);assert.deepEqual(x.results[0].gaps,[{start:112,end:115,distance:3}]);assert.deepEqual(x.results[0].overlaps,[{start:106,end:108,distance:2,activeTrips:2}]);assert.equal(x.results[2].zeroDistanceTrips,1);
});
test('odometer nested overlap, duplicate, outside bounds, stale unit, missing admin',()=>{
 const f=fixture(odo),w=f.windows[0],r=f.trips[0];let x=execute(odo,{...f,windows:[w],trips:[{...r,end:120},{...r,tripId:'N',evidenceRef:'N',start:102,end:108},{...r,tripId:'M',evidenceRef:'M',start:105,end:110}]});assert.equal(x.results[0].overlapDistance,8);assert.equal(x.results[0].coveredDistance,20);assert.deepEqual(x.results[0].overlaps.map(y=>y.activeTrips),[2,3,2]);
 for(const rs of [[r,r],[{...r,start:99}],[{...r,end:121}],[{...r,unit:'mi'}],[{...r,tripId:null}]])assert.equal(execute(odo,{...f,windows:[w],trips:rs}).results[0].route,'held');
 x=execute(odo,{...f,windows:[w],trips:[]});assert.equal(x.results[0].coveredDistance,0);assert.equal(x.results[0].uncoveredDistance,20);
});
test('fuel full anchors closing plus partial only, zero distance and missing anchor held',()=>{
 const x=execute(fuel);assert.deepEqual(routes(x),['complete','held','held']);assert.deepEqual(x.results.map(r=>r.distance),[100,null,null]);assert.deepEqual(x.results.map(r=>r.closingPlusPartialVolume),[20,null,null]);assert.deepEqual(x.results.map(r=>r.distancePerVolume),[5,null,null]);assert.equal(x.results[0].partialCount,1);
});
test('fuel duplicate fill, stale version, unknown completeness, wrong unit, nonpositive volume and contrary middle',()=>{
 const f=fixture(fuel),i=f.intervals[0],fs=f.fills.slice(0,3);
 for(const fills of [[...fs,fs[1]],[fs[0],{...fs[1],volumeUnit:'US-gal'},fs[2]],[fs[0],{...fs[1],volume:0},fs[2]],[fs[0],{...fs[1],fillType:'full'},fs[2]],[fs[0],{...fs[1],odometer:201},fs[2]],[fs[0],{...fs[1],version:'V0'},fs[2]],[fs[0],{...fs[1],evidenceRef:null},fs[2]],[fs[0],{...fs[1],observedAt:fs[2].observedAt},fs[2]]]){const x=execute(fuel,{...f,intervals:[i],fills});assert.equal(x.results[0].route,'held');assert.equal(x.results[0].distancePerVolume,null);}
 let x=execute(fuel,{...f,intervals:[{...i,recordSetComplete:null}],fills:fs});assert.equal(x.results[0].route,'held');
 x=execute(fuel,{...f,intervals:[i],fills:[fs[0],fs[2]]});assert.equal(x.results[0].closingPlusPartialVolume,15);assert.equal(x.results[0].distancePerVolume,100/15);
});
test('all strict cutoff, same offset instant and malformed envelope',()=>{
 for(const s of slugs){const f=fixture(s);assert.throws(()=>execute(s,{...f,cutoff:'2027-01-31T12:00'}),/cutoff/);assert.throws(()=>execute(s,{...f,cutoff:'2027-02-30T12:00Z'}),/cutoff/);assert.equal(execute(s,{...f,cutoff:'2027-01-31T17:30+05:30'}).cutoff,'2027-01-31T12:00Z');assert.throws(()=>evaluate(read(s).nodes[2].parameters.jsCode,[]),/envelope/);}
});
test('fuel multiple intervals for same vehicle held; shared boundary fill or evidence cannot reuse in one invocation',()=>{
 const f=fixture(fuel),i=f.intervals[0],fs=f.fills.slice(0,3);
 let x=execute(fuel,{...f,intervals:[i,{...i,intervalKey:'NEXT',intervalRowId:'NEW',openingFillId:'N-OPEN',closingFillId:'N-CLOSE',intervalRef:'NEW'}],fills:fs});assert.deepEqual(routes(x),['held','held']);assert.deepEqual(x.results.map(r=>r.distancePerVolume),[null,null]);
 const g=f.intervals[1],gs=f.fills.slice(3,5).map((r,j)=>({...r,odometer:300+100*j}));
 gs[0].evidenceRef=fs[2].evidenceRef;
 x=execute(fuel,{...f,intervals:[i,g],fills:[...fs,...gs]});assert.deepEqual(routes(x),['held','held']);
});
