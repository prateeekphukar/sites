import {statSync,readFileSync} from 'node:fs';
import {run as a} from './scope-baseline-delta/index.mjs';
import {run as b} from './handoff-exception-remediation/index.mjs';
import {run as c} from './support-policy-escalation/index.mjs';
import {run as d} from './client-feedback-conflict-resolution/index.mjs';
import {run as e} from './change-impact-dependency-review/index.mjs';
const tools={'scope-baseline-delta':a,'handoff-exception-remediation':b,'support-policy-escalation':c,'client-feedback-conflict-resolution':d,'change-impact-dependency-review':e};
try{
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw new Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 if(!statSync(file).isFile()||statSync(file).size>1000000)throw new Error('Explicit input file ≤1 MB required');
 const b=readFileSync(file);if(b.length>1000000)throw new Error('input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(b.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
