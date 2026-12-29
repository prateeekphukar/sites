import {statSync,readFileSync} from 'node:fs';
import {run as t0} from './asset-attribution-completeness/index.mjs';
import {run as t1} from './asset-usage-scope-review/index.mjs';
import {run as t2} from './assignment-deadline-capacity-check/index.mjs';
import {run as t3} from './assignment-submission-evidence-check/index.mjs';
import {run as t4} from './pantry-use-first-review/index.mjs';
import {run as t5} from './warranty-evidence-readiness/index.mjs';
const tools={'asset-attribution-completeness':t0,'asset-usage-scope-review':t1,'assignment-deadline-capacity-check':t2,'assignment-submission-evidence-check':t3,'pantry-use-first-review':t4,'warranty-evidence-readiness':t5};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
