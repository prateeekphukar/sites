import {statSync,readFileSync} from 'node:fs';
import {run as t0} from './appointment-attendance-outcome-audit/index.mjs';
import {run as t1} from './appointment-buffer-conflict-check/index.mjs';
import {run as t2} from './appointment-confirmation-evidence-gate/index.mjs';
import {run as t3} from './appointment-reschedule-state-reconcile/index.mjs';
import {run as t4} from './cancelled-slot-waitlist-match/index.mjs';
import {run as t5} from './service-session-credit-reconcile/index.mjs';
const tools={'appointment-attendance-outcome-audit':t0,'appointment-buffer-conflict-check':t1,'appointment-confirmation-evidence-gate':t2,'appointment-reschedule-state-reconcile':t3,'cancelled-slot-waitlist-match':t4,'service-session-credit-reconcile':t5};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
