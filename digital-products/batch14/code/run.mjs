import {statSync,readFileSync} from 'node:fs';
import {run as a} from './trip-expense-explicit-share-reconcile/index.mjs';
import {run as b} from './trip-settlement-record-balance-reconcile/index.mjs';
import {run as c} from './book-edition-copy-identity-reconcile/index.mjs';
import {run as d} from './book-series-volume-ownership-coverage/index.mjs';
import {run as e} from './scan-page-order-completeness-reconcile/index.mjs';
import {run as f} from './scan-index-field-evidence-comparison/index.mjs';
const tools={'trip-expense-explicit-share-reconcile':a,'trip-settlement-record-balance-reconcile':b,'book-edition-copy-identity-reconcile':c,'book-series-volume-ownership-coverage':d,'scan-page-order-completeness-reconcile':e,'scan-index-field-evidence-comparison':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
