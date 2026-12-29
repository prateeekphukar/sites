import {statSync,readFileSync} from 'node:fs';
import {run as a} from './consignment-item-custody-state-reconcile/index.mjs';
import {run as b} from './consignment-sale-statement-line-coverage/index.mjs';
import {run as c} from './sewing-fabric-piece-reservation-check/index.mjs';
import {run as d} from './sewing-pattern-piece-cut-count-reconcile/index.mjs';
import {run as e} from './vehicle-trip-odometer-coverage-audit/index.mjs';
import {run as f} from './vehicle-full-fill-interval-fuel-evidence/index.mjs';
const tools={'consignment-item-custody-state-reconcile':a,'consignment-sale-statement-line-coverage':b,'sewing-fabric-piece-reservation-check':c,'sewing-pattern-piece-cut-count-reconcile':d,'vehicle-trip-odometer-coverage-audit':e,'vehicle-full-fill-interval-fuel-evidence':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
