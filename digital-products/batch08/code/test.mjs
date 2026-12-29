import test from 'node:test';import assert from 'node:assert/strict';import {readFileSync} from 'node:fs';import {execFileSync,spawnSync} from 'node:child_process';
import {run as a} from './appointment-attendance-outcome-audit/index.mjs';import {run as w} from './cancelled-slot-waitlist-match/index.mjs';import {run as b} from './appointment-buffer-conflict-check/index.mjs';import {run as r} from './appointment-reschedule-state-reconcile/index.mjs';import {run as s} from './service-session-credit-reconcile/index.mjs';import {run as c} from './appointment-confirmation-evidence-gate/index.mjs';
const ids=['appointment-attendance-outcome-audit','cancelled-slot-waitlist-match','appointment-buffer-conflict-check','appointment-reschedule-state-reconcile','service-session-credit-reconcile','appointment-confirmation-evidence-gate'],fns=[a,w,b,r,s,c],load=(id,file='sample')=>JSON.parse(readFileSync(new URL('./'+id+'/'+file+'.json',import.meta.url),'utf8'));
const cases=[
 [
 ['completed minutes',x=>assert.equal(a(x).totals.completedScheduledMinutes,60)],
 ['count denominator excludes cancelled, unknown and future',x=>{const z=a(x).totals;assert.deepEqual([z.completedCount,z.noShowCount,z.attendanceDenominator,z.noShowRate],[1,1,2,0.5])}],
 ['zero denominator gives null rate',x=>{x.appointments=x.appointments.filter(y=>!['A','B'].includes(y.id));const z=a(x).totals;assert.deepEqual([z.completedCount,z.noShowCount,z.attendanceDenominator,z.noShowRate],[0,0,0,null])}],
 ['no show minutes',x=>assert.equal(a(x).totals.noShowScheduledMinutes,30)],
 ['future cancelled separate',x=>assert.deepEqual(a(x).cancelled.map(y=>y.id),['C'])],
 ['future completed record separate',x=>assert.deepEqual(a(x).futureOrOngoing.map(y=>y.id),['D'])],
 ['unknown ending at cutoff',x=>assert.deepEqual(a(x).unknown.map(y=>y.id),['E'])],
 ['duplicate ID rejected',x=>{x.appointments.push(x.appointments[0]);assert.throws(()=>a(x))}]
 ],
 [
 ['only consented matching candidate',x=>assert.deepEqual(w(x).candidates.map(y=>y.id),['W1'])],
 ['opt-in expiring before slot excluded',x=>{x.waitlist[0].optInUntil='2027-01-05T12:59+05:30';assert.deepEqual(w(x).excluded.find(y=>y.id==='W1').reasons,['opt-in-expires-before-slot'])}],
 ['opt-in expiry exactly at slot start included',x=>{x.waitlist[0].optInUntil='2027-01-05T13:00+05:30';assert.deepEqual(w(x).candidates.map(y=>y.id),['W1'])}],
 ['expired opt-in excluded',x=>{x.waitlist[0].optInUntil='2027-01-05T07:59+05:30';assert.equal(w(x).candidates.length,0)}],
 ['service mismatch excluded',x=>{x.waitlist[0].serviceId='OTHER';assert.equal(w(x).candidates.length,0)}],
 ['provider mismatch excluded',x=>{x.waitlist[0].providerIds=['P2'];assert.equal(w(x).candidates.length,0)}],
 ['too-long duration excluded',x=>{x.waitlist[0].durationMinutes=61;assert.equal(w(x).candidates.length,0)}],
 ['not cancelled excludes all',x=>{x.slot.cancelled=false;assert.equal(w(x).candidates.length,0)}]
 ],
 [
 ['two buffer conflicts',x=>assert.deepEqual(b(x).conflicts.map(y=>y.kind),['buffer-overlap','buffer-overlap'])],
 ['resource conflict independently identified',x=>assert.deepEqual(b(x).conflicts[0].sharedResources,['CHAIR1'])],
 ['provider conflict independently identified',x=>assert.deepEqual(b(x).conflicts[1].sharedProviders,['P1'])],
 ['touching intervals not conflicting',x=>{x.appointments[0].cleanupMinutes=5;assert.equal(b(x).conflicts.length,0)}],
 ['negative buffer rejected',x=>{x.appointments[0].setupMinutes=-1;assert.throws(()=>b(x))}],
 ['invalid date rejected',x=>{x.appointments[0].start='2027-02-30T09:00+05:30';assert.throws(()=>b(x))}]
 ],
 [
 ['chain consistent',x=>assert.equal(r(x).activeId,'S2')],
 ['pending holds',x=>{x.slots[1].status='pending';assert.equal(r(x).status,'hold')}],
 ['duplicate active held',x=>{x.slots[0].status='active';assert.equal(r(x).status,'hold')}],
 ['wrong replacement held',x=>{x.slots[1].replacesId='UNKNOWN';assert.ok(r(x).issues.includes('replacement-link-mismatch:S2'))}],
 ['duplicate version held',x=>{x.slots[1].version=1;assert.ok(r(x).issues.includes('duplicate-version:1'))}],
 ['duplicate slot ID rejected',x=>{x.slots[1].id='S1';assert.throws(()=>r(x))}]
 ],
 [
 ['completed units only',x=>assert.equal(s(x).completedUnits,2)],
 ['pending held',x=>assert.equal(s(x).status,'hold')],
 ['unrelated separately listed',x=>assert.deepEqual(s(x).unrelatedIds,['S3'])],
 ['voided held',x=>{x.sessions[1].status='voided';assert.ok(s(x).issues.includes('voided-sessions-review'))}],
 ['overage no clipping',x=>{x.allowance=1;assert.equal(s(x).recordedBalance,-1)}],
 ['duplicate sessions rejected',x=>{x.sessions.push(x.sessions[0]);assert.throws(()=>s(x))}]
 ],
 [
 ['current confirmation reference ready',x=>assert.equal(c(x).status,'recorded-evidence-ready-for-review')],
 ['stale reference cannot support current version',x=>{x.confirmations.pop();assert.equal(c(x).status,'hold')}],
 ['unlisted channel held',x=>{x.reminderChannel='sms';assert.ok(c(x).issues.includes('reminder-channel-not-listed'))}],
 ['duplicate current references held',x=>{x.confirmations.push({...x.confirmations[1],id:'C3'});assert.equal(c(x).status,'hold')}],
 ['declined current contradictory',x=>{x.confirmations.push({...x.confirmations[1],id:'C3',status:'declined'});assert.deepEqual(c(x).conflictingIds,['C3'])}],
 ['future-dated confirmation held',x=>{x.confirmations[1].recordedAt='2027-01-05T09:00+05:30';assert.equal(c(x).status,'hold')}]
 ]
];
for(let i=0;i<ids.length;i++){const id=ids[i];for(const [title,fn] of cases[i])test(id+': '+title,()=>fn(load(id)));test(id+': actual CLI fixture',()=>{const actual=JSON.parse(execFileSync(process.execPath,['run.mjs',id,id+'/sample.json'],{cwd:new URL('.',import.meta.url),encoding:'utf8'}));assert.deepEqual(actual,load(id,'expected'));assert.deepEqual(actual,fns[i](load(id)))})}
test('invalid CLI command rejected',()=>{const r=spawnSync(process.execPath,['run.mjs','constructor','nowhere'],{cwd:new URL('.',import.meta.url),encoding:'utf8'});assert.equal(r.status,1);assert.match(r.stderr,/Input rejected/)});
