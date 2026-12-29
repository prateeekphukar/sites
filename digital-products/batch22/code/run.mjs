import {statSync,readFileSync} from 'node:fs';
import {run as a} from './decorative-print-spool-usage-balance-reconcile/index.mjs';
import {run as b} from './decorative-print-batch-piece-outcome-reconcile/index.mjs';
import {run as c} from './pottery-studio-piece-pickup-evidence/index.mjs';
import {run as d} from './pottery-test-tile-record-identity-reconcile/index.mjs';
import {run as e} from './backup-snapshot-window-evidence-audit/index.mjs';
import {run as f} from './backup-restore-sample-verification-coverage/index.mjs';
const tools={'decorative-print-spool-usage-balance-reconcile':a,'decorative-print-batch-piece-outcome-reconcile':b,'pottery-studio-piece-pickup-evidence':c,'pottery-test-tile-record-identity-reconcile':d,'backup-snapshot-window-evidence-audit':e,'backup-restore-sample-verification-coverage':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
