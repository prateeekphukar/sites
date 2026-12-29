import {statSync,readFileSync} from 'node:fs';
import {run as a} from './catalog-channel-variant-key-crosswalk/index.mjs';
import {run as b} from './catalog-channel-price-snapshot-reconcile/index.mjs';
import {run as c} from './rental-turnover-window-task-time-evidence/index.mjs';
import {run as d} from './rental-linen-state-count-reconcile/index.mjs';
import {run as e} from './newsletter-issue-block-order-evidence/index.mjs';
import {run as f} from './newsletter-link-slot-destination-reconcile/index.mjs';
const tools={'catalog-channel-variant-key-crosswalk':a,'catalog-channel-price-snapshot-reconcile':b,'rental-turnover-window-task-time-evidence':c,'rental-linen-state-count-reconcile':d,'newsletter-issue-block-order-evidence':e,'newsletter-link-slot-destination-reconcile':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
