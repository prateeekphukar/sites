import {statSync,readFileSync} from 'node:fs';
import {run as a} from './recipe-yield-proportion-scale/index.mjs';
import {run as b} from './kitchen-batch-observed-yield-variance/index.mjs';
import {run as c} from './language-scenario-intent-evidence/index.mjs';
import {run as d} from './language-correction-recurrence-check/index.mjs';
import {run as e} from './knitting-swatch-gauge-comparison/index.mjs';
import {run as f} from './knitting-section-row-progress-reconcile/index.mjs';
const tools={'recipe-yield-proportion-scale':a,'kitchen-batch-observed-yield-variance':b,'language-scenario-intent-evidence':c,'language-correction-recurrence-check':d,'knitting-swatch-gauge-comparison':e,'knitting-section-row-progress-reconcile':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
