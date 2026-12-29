import {statSync,readFileSync} from 'node:fs';
import {run as a} from './seed-batch-emergence-observation/index.mjs';
import {run as b} from './seedling-stage-quantity-reconcile/index.mjs';
import {run as c} from './pet-sitter-routine-task-evidence/index.mjs';
import {run as d} from './pet-sitter-supply-handoff-readiness/index.mjs';
import {run as e} from './workshop-consumable-kit-allocation/index.mjs';
import {run as f} from './workshop-kit-component-completeness/index.mjs';
const tools={'seed-batch-emergence-observation':a,'seedling-stage-quantity-reconcile':b,'pet-sitter-routine-task-evidence':c,'pet-sitter-supply-handoff-readiness':d,'workshop-consumable-kit-allocation':e,'workshop-kit-component-completeness':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
