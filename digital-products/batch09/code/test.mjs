import test from 'node:test';import assert from 'node:assert/strict';import {readFileSync} from 'node:fs';import {execFileSync,spawnSync} from 'node:child_process';
import {run as a} from './move-box-arrival-manifest-reconcile/index.mjs';
import {run as b} from './move-item-condition-evidence-pair/index.mjs';
import {run as c} from './shared-home-essentials-assignment-conflict/index.mjs';
import {run as d} from './shared-gear-loan-capacity-check/index.mjs';
import {run as e} from './gear-return-inspection-clearance/index.mjs';
import {run as f} from './utility-meter-reading-discrepancy/index.mjs';
const ids=['move-box-arrival-manifest-reconcile','move-item-condition-evidence-pair','shared-home-essentials-assignment-conflict','shared-gear-loan-capacity-check','gear-return-inspection-clearance','utility-meter-reading-discrepancy'],fns=[a,b,c,d,e,f],
load=(id,file='sample')=>JSON.parse(readFileSync(new URL('./'+id+'/'+file+'.json',import.meta.url),'utf8'));
const cases=[
 [
 ['unknown dispatch cannot match',x=>{x.dispatch[0].state='unknown';assert.equal(a(x).rows[0].status,'hold')}],
 ['same receipt used across boxes holds both',x=>{x.arrivals[1].receiptRef='R01';const z=a(x).rows;assert.deepEqual(z[0].reasons,['duplicate-receipt-reference']);assert.deepEqual(z[2].reasons,['duplicate-receipt-reference'])}],
 ['missing reference held',x=>{x.arrivals[0].receiptRef=null;assert.deepEqual(a(x).rows[0].reasons,['missing-receipt-reference'])}],
 ['duplicate dispatch held',x=>{x.dispatch.push(x.dispatch[0]);assert.deepEqual(a(x).rows[0].reasons,['duplicate-dispatch'])}],
 ['wrong room not arrival success',x=>assert.equal(a(x).rows[2].status,'wrong-room')],
 ['empty dispatch and arrival sets',x=>{x.dispatch=[];x.arrivals=[];assert.equal(a(x).totals.uniqueBoxIds,0)}],
 ['packed evidence does not mean dispatched',x=>{x.dispatch[0].state='packed';assert.equal(a(x).rows[0].status,'hold')}]
 ],
 [
 ['reuse reference across items holds both',x=>{x.evidence[2].ref='E01';const z=b(x).rows;assert.deepEqual(z[0].reasons,['reused-reference']);assert.deepEqual(z[1].reasons,['reused-reference'])}],
 ['contradictory extra after held',x=>{x.evidence.push({...x.evidence[1],ref:'EX',condition:'damage-recorded'});assert.deepEqual(b(x).rows[0].reasons,['multiple-after'])}],
 ['same timestamps held',x=>{x.evidence[1].recordedAt=x.evidence[0].recordedAt;assert.deepEqual(b(x).rows[0].reasons,['non-increasing-evidence-time'])}],
 ['missing reference time held',x=>{x.evidence[0].recordedAt=null;assert.deepEqual(b(x).rows[0].reasons,['missing-recorded-time'])}],
 ['duplicate item ID held',x=>{x.items.push('I01');assert.deepEqual(b(x).rows[0].reasons,['duplicate-item-id'])}],
 ['0 denominator blank/null',x=>{x.items=[];assert.equal(b(x).totals.coverage,null)}],
 ['date malformed rejected',x=>{x.evidence[0].recordedAt='2027-02-30T09:00Z';assert.throws(()=>b(x))}]
 ],
 [
 ['duplicate commitment ID holds both shared rows',x=>{x.commitments[1].commitmentId='C1';const z=c(x).rows;assert.equal(z[0].status,'hold');assert.equal(z[1].status,'hold')}],
 ['unknown commitment status excludes metric',x=>{x.commitments[0].status='unknown';assert.equal(c(x).rows[0].committedQuantity,null)}],
 ['planned commitment not counted',x=>assert.equal(c(x).rows[1].committedQuantity,3)],
 ['same owner split commitments okay',x=>{x.commitments[2].status='committed';assert.equal(c(x).rows[1].status,'matched-commitment')}],
 ['different owner equal quantity still review',x=>{x.commitments[0].owner='P2';assert.deepEqual(c(x).rows[0].reasons,['commitment-owner-mismatch'])}],
 ['personal need not flagged for shared conflict',x=>assert.equal(c(x).rows[4].status,'personal-excluded')],
 ['negative quantity rejects',x=>{x.commitments[0].quantity=-1;assert.throws(()=>c(x))}],
 ['duplicate need held',x=>{x.needs.push(x.needs[0]);assert.deepEqual(c(x).rows[0].reasons,['duplicate-need-id'])}]
 ],
 [
 ['confirmed peak across 10:00–11:00',x=>assert.equal(d(x).rows[0].peakConfirmedUnits,4)],
 ['touching intervals half-open',x=>assert.equal(d(x).rows[1].minimumHeadroom,0)],
 ['requested excluded, confirmed adds four',x=>{x.loans[3].status='confirmed';assert.equal(d(x).rows[0].peakConfirmedUnits,8)}],
 ['same absolute instant across offsets',x=>{x.loans[5].start='2027-01-03T16:30+05:30';assert.equal(d(x).rows[1].peakConfirmedUnits,2)}],
 ['zero stock and no loans valid',x=>{x.pools.push({poolId:'ZERO',usableUnits:0});assert.equal(d(x).rows[3].minimumHeadroom,0)}],
 ['duplicate loan ID across pools holds both',x=>{x.loans[4].loanId='L1';const z=d(x).rows;assert.deepEqual(z[0].reasons,['duplicate-loan-id']);assert.deepEqual(z[1].reasons,['duplicate-loan-id'])}],
 ['negative units rejected',x=>{x.loans[0].units=-1;assert.throws(()=>d(x))}],
 ['reversed interval rejected',x=>{x.loans[0].end=x.loans[0].start;assert.throws(()=>d(x))}],
 ['pool duplicate holds',x=>{x.pools.push(x.pools[0]);assert.equal(d(x).rows[0].status,'hold')}]
 ],
 [
 ['split exact quantity and evidence gives record-complete',x=>assert.equal(e(x).rows[1].status,'recorded-complete-review')],
 ['no return record not assumed zero',x=>assert.equal(e(x).rows[4].returnedUnits,null)],
 ['unknown component holds otherwise complete loan',x=>assert.equal(e(x).loanReviews[0].status,'hold')],
 ['complete loan when unrelated component removed',x=>{x.returns.pop();assert.equal(e(x).loanReviews[0].status,'recorded-complete-review')}],
 ['duplicate return ID holds and null total',x=>{x.returns[2].returnId='R2';const z=e(x).rows[1];assert.equal(z.returnedUnits,null);assert.deepEqual(z.reasons,['duplicate-return-id'])}],
 ['duplicate inspection evidence holds both',x=>{x.returns[1].inspectionRef='E1';const z=e(x).rows;assert.deepEqual(z[0].reasons,['duplicate-inspection-reference']);assert.deepEqual(z[1].reasons,['duplicate-inspection-reference'])}],
 ['missing evidence holds ready line',x=>{x.returns[0].inspectionRef=null;assert.deepEqual(e(x).rows[0].reasons,['missing-inspection-reference'])}],
 ['unknown returned quantity held',x=>{x.returns[0].returnedUnits=null;assert.equal(e(x).rows[0].returnedUnits,null)}],
 ['ordinary excess not clipped',x=>{x.returns[0].returnedUnits=3;assert.equal(e(x).rows[0].returnedUnits,3);assert.deepEqual(e(x).rows[0].reasons,['excess-units'])}],
 ['inspection not recorded held',x=>{x.returns[0].inspection='not-inspected';assert.equal(e(x).rows[0].status,'hold')}]
 ],
 [
 ['positive exact tolerance accepted',x=>assert.equal(f(x).rows[0].status,'within-entered-tolerance')],
 ['absolute delta signed, negative mismatch',x=>assert.equal(f(x).rows[1].delta,-40)],
 ['same unit and meter exact date required',x=>assert.equal(f(x).rows[4].status,'hold')],
 ['duplicate boundaries held',x=>{x.readings.push({...x.readings[0],readingId:'R9'});assert.deepEqual(f(x).rows[0].reasons,['duplicate-start-boundary'])}],
 ['duplicate period held without ID repeat',x=>{x.reports.push({...x.reports[0],reportId:'P9'});assert.deepEqual(f(x).rows[0].reasons,['duplicate-reported-period'])}],
 ['reused reading ID across meters holds both',x=>{x.readings[2].readingId='R1';const z=f(x).rows;assert.deepEqual(z[0].reasons,['duplicate-reading-id']);assert.deepEqual(z[1].reasons,['duplicate-reading-id'])}],
 ['unknown report quantity held',x=>{x.reports[0].reportedUsage=null;assert.equal(f(x).rows[0].observedUsage,null)}],
 ['exact zero usage not unknown',x=>{x.readings[1].value=1000;x.reports[0].reportedUsage=0;const z=f(x).rows[0];assert.equal(z.observedUsage,0);assert.equal(z.status,'within-entered-tolerance')}],
 ['bad date rejected',x=>{x.readings[0].day='2027-02-30';assert.throws(()=>f(x))}],
 ['negative tolerance rejected',x=>{x.reports[0].tolerance=-1;assert.throws(()=>f(x))}]
 ]
];
for(let i=0;i<ids.length;i++){const id=ids[i];for(const [title,fn] of cases[i])test(id+': '+title,()=>fn(load(id)));test(id+': actual CLI independently authored fixture',()=>{const actual=JSON.parse(execFileSync(process.execPath,['run.mjs',id,id+'/sample.json'],{cwd:new URL('.',import.meta.url),encoding:'utf8'}));assert.deepEqual(actual,load(id,'expected'));assert.deepEqual(actual,fns[i](load(id)))})}
test('invalid CLI command rejected',()=>{const r=spawnSync(process.execPath,['run.mjs','constructor','nowhere'],{cwd:new URL('.',import.meta.url),encoding:'utf8'});assert.equal(r.status,1);assert.match(r.stderr,/Input rejected/)});
test('invalid file rejected',()=>{const r=spawnSync(process.execPath,['run.mjs',ids[0],'missing.json'],{cwd:new URL('.',import.meta.url),encoding:'utf8'});assert.equal(r.status,1);assert.match(r.stderr,/Input rejected/)});
