import {statSync,readFileSync} from 'node:fs';
import {run as a} from './household-part-reference-evidence-match/index.mjs';
import {run as b} from './household-service-visit-task-record-reconcile/index.mjs';
import {run as c} from './in-kind-offer-receipt-quantity-reconcile/index.mjs';
import {run as d} from './in-kind-purpose-disposition-evidence-reconcile/index.mjs';
import {run as e} from './utility-bill-period-coverage-audit/index.mjs';
import {run as f} from './utility-bill-line-total-evidence-reconcile/index.mjs';
const tools={'household-part-reference-evidence-match':a,'household-service-visit-task-record-reconcile':b,'in-kind-offer-receipt-quantity-reconcile':c,'in-kind-purpose-disposition-evidence-reconcile':d,'utility-bill-period-coverage-audit':e,'utility-bill-line-total-evidence-reconcile':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
