import {statSync,readFileSync} from 'node:fs';
import {run as a} from './event-seating-pair-constraint-audit/index.mjs';
import {run as b} from './event-confirmed-meal-count-reconcile/index.mjs';
import {run as c} from './peer-review-pair-allocation-coverage/index.mjs';
import {run as d} from './peer-review-assignment-submission-reconcile/index.mjs';
import {run as e} from './software-named-seat-entitlement-audit/index.mjs';
import {run as f} from './software-seat-release-evidence-reconcile/index.mjs';
const tools={'event-seating-pair-constraint-audit':a,'event-confirmed-meal-count-reconcile':b,'peer-review-pair-allocation-coverage':c,'peer-review-assignment-submission-reconcile':d,'software-named-seat-entitlement-audit':e,'software-seat-release-evidence-reconcile':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
