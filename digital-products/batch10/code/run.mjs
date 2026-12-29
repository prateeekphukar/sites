import {statSync,readFileSync} from 'node:fs';
import {run as a} from './report-source-freshness-cutoff-gate/index.mjs';
import {run as b} from './report-required-partition-coverage/index.mjs';
import {run as c} from './controlled-document-distribution-acknowledgement/index.mjs';
import {run as d} from './superseded-document-copy-retrieval-audit/index.mjs';
import {run as e} from './membership-dues-evidence-allocation/index.mjs';
import {run as f} from './membership-roster-effective-status-reconcile/index.mjs';
const tools={'report-source-freshness-cutoff-gate':a,'report-required-partition-coverage':b,'controlled-document-distribution-acknowledgement':c,'superseded-document-copy-retrieval-audit':d,'membership-dues-evidence-allocation':e,'membership-roster-effective-status-reconcile':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
