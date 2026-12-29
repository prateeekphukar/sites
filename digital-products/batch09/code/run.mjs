import {statSync,readFileSync} from 'node:fs';
import {run as a} from './move-box-arrival-manifest-reconcile/index.mjs';
import {run as b} from './move-item-condition-evidence-pair/index.mjs';
import {run as c} from './shared-home-essentials-assignment-conflict/index.mjs';
import {run as d} from './shared-gear-loan-capacity-check/index.mjs';
import {run as e} from './gear-return-inspection-clearance/index.mjs';
import {run as f} from './utility-meter-reading-discrepancy/index.mjs';
const tools={'move-box-arrival-manifest-reconcile':a,'move-item-condition-evidence-pair':b,'shared-home-essentials-assignment-conflict':c,'shared-gear-loan-capacity-check':d,'gear-return-inspection-clearance':e,'utility-meter-reading-discrepancy':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
