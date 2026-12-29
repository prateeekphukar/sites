import test from 'node:test';import assert from 'node:assert/strict';import {readFileSync} from 'node:fs';import {execFileSync,spawnSync} from 'node:child_process';
import {run as w} from './warranty-evidence-readiness/index.mjs';import {run as p} from './pantry-use-first-review/index.mjs';import {run as d} from './assignment-deadline-capacity-check/index.mjs';import {run as s} from './assignment-submission-evidence-check/index.mjs';import {run as u} from './asset-usage-scope-review/index.mjs';import {run as a} from './asset-attribution-completeness/index.mjs';
const ids=['warranty-evidence-readiness','pantry-use-first-review','assignment-deadline-capacity-check','assignment-submission-evidence-check','asset-usage-scope-review','asset-attribution-completeness'],fns=[w,p,d,s,u,a],load=(id,file='sample')=>JSON.parse(readFileSync(new URL('./'+id+'/'+file+'.json',import.meta.url),'utf8'));
const cases=[
 [
  ['contradiction holds',x=>assert.deepEqual(w(x).contradictoryReceiptIds,['R2'])],
  ['valid reference ready',x=>{x.receipts.pop();assert.equal(w(x).status,'ready-for-document-review')}],
  ['missing purchase holds',x=>{x.purchaseDate=null;assert.ok(w(x).issues.includes('purchase-date-missing'))}],
  ['purchase after issue',x=>{x.purchaseDate='2027-01-01';assert.ok(w(x).issues.includes('purchase-after-issue'))}],
  ['receipt reference required',x=>{x.receipts[0].reference=null;assert.ok(w(x).issues.includes('matching-receipt-reference-missing'))}],
  ['invalid calendar rejected',x=>{x.issueDate='2026-02-30';assert.throws(()=>w(x))}]
 ],
 [
  ['date order and signed offsets',x=>assert.deepEqual(p(x).labelDateReviewOrder.map(y=>[y.id,y.daysRelativeToAsOf]),[['P1',-1],['P2',7]])],
  ['unknown label flagged',x=>assert.deepEqual(p(x).unknownLabelReview.map(y=>y.id),['P3'])],
  ['zero stock excluded',x=>assert.deepEqual(p(x).zeroQuantityIds,['P4'])],
  ['negative quantity rejected',x=>{x.items[0].quantity=-1;assert.throws(()=>p(x))}],
  ['invalid calendar rejected',x=>{x.items[0].labelDate='2027-02-31';assert.throws(()=>p(x))}],
  ['duplicate ID rejected',x=>{x.items.push(x.items[0]);assert.throws(()=>p(x))}]
 ],
 [
  ['clips both boundaries',x=>assert.deepEqual(d(x).slots,[{id:'S1',usableMinutes:60},{id:'S2',usableMinutes:60}])],
  ['shortfall 40',x=>assert.equal(d(x).shortfallMinutes,40)],
  ['enough capacity',x=>{x.remainingMinutes=90;assert.equal(d(x).status,'capacity-listed')}],
  ['overlap rejected',x=>{x.slots[1].start='2026-12-29T09:30+05:30';assert.throws(()=>d(x))}],
  ['missing offset rejected',x=>{x.slots[0].start='2026-12-29T08:30';assert.throws(()=>d(x))}],
  ['past deadline fail closed',x=>{x.deadline='2026-12-29T08:00+05:30';assert.equal(d(x).status,'deadline-past')}]
 ],
 [
  ['stale version held',x=>assert.ok(s(x).issues.includes('attachment-evidence:appendix'))],
  ['all references current',x=>{x.attachments[1].version='A3';assert.equal(s(x).status,'references-complete')}],
  ['receipt absent held',x=>{x.receipt=null;assert.equal(s(x).receiptMatches,false)}],
  ['wrong receipt version held',x=>{x.receipt.rubricVersion='R1';assert.equal(s(x).receiptMatches,false)}],
  ['duplicate mapping held',x=>{x.attachments.push({...x.attachments[0],id:'F3'});assert.ok(s(x).issues.includes('attachment-evidence:essay'))}],
  ['duplicate requirement ID rejected',x=>{x.requirements.push(x.requirements[0]);assert.throws(()=>s(x))}]
 ],
 [
  ['overlap unknown holds',x=>assert.equal(u(x).status,'hold')],
  ['full interval supported',x=>{x.permissions.pop();assert.equal(u(x).status,'metadata-in-scope')}],
  ['wrong channel holds',x=>{x.plannedUse.channel='social';assert.ok(u(x).issues.includes('full-interval-permission-reference-missing'))}],
  ['old version excluded',x=>{x.plannedUse.permissionVersion='V3';assert.equal(u(x).supportingIds.length,0)}],
  ['denial overlap held',x=>{x.permissions[1].status='deny';assert.deepEqual(u(x).conflictingOrUnknownIds,['P2'])}],
  ['reversed interval rejected',x=>{x.plannedUse.end='2027-01-01';assert.throws(()=>u(x))}]
 ],
 [
  ['mismatch held',x=>assert.equal(a(x).review[1].status,'hold')],
  ['exact credit matches',x=>{x.uses.pop();assert.equal(a(x).status,'references-complete')}],
  ['missing creator flagged',x=>{x.assets[0].creator=null;assert.ok(a(x).review[0].issues.includes('creator-missing'))}],
  ['unknown asset flagged',x=>{x.uses[0].assetId='UNKNOWN';assert.ok(a(x).review[0].issues.includes('asset-record-missing'))}],
  ['placed credit missing flagged',x=>{x.uses[0].renderedCredit=null;assert.ok(a(x).review[0].issues.includes('placed-credit-missing'))}],
  ['duplicate usage ID rejected',x=>{x.uses.push(x.uses[0]);assert.throws(()=>a(x))}]
 ]
];
for(let i=0;i<ids.length;i++){const id=ids[i];for(const [title,fn] of cases[i])test(id+': '+title,()=>fn(load(id)));test(id+': actual CLI fixture',()=>{const actual=JSON.parse(execFileSync(process.execPath,['run.mjs',id,id+'/sample.json'],{cwd:new URL('.',import.meta.url),encoding:'utf8'}));assert.deepEqual(actual,load(id,'expected'));assert.deepEqual(actual,fns[i](load(id)))})}
test('invalid CLI command rejected',()=>{const r=spawnSync(process.execPath,['run.mjs','constructor','nowhere'],{cwd:new URL('.',import.meta.url),encoding:'utf8'});assert.equal(r.status,1);assert.match(r.stderr,/Input rejected/)});
