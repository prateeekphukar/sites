import {statSync,readFileSync} from 'node:fs';
import {run as a} from './garden-harvest-container-net-weight-reconcile/index.mjs';
import {run as b} from './garden-harvest-disposition-quantity-reconcile/index.mjs';
import {run as c} from './translation-word-count-category-total-reconcile/index.mjs';
import {run as d} from './translation-glossary-required-term-review-coverage/index.mjs';
import {run as e} from './art-commission-stage-version-sequence-audit/index.mjs';
import {run as f} from './art-edition-number-delivery-audit/index.mjs';
const tools={'garden-harvest-container-net-weight-reconcile':a,'garden-harvest-disposition-quantity-reconcile':b,'translation-word-count-category-total-reconcile':c,'translation-glossary-required-term-review-coverage':d,'art-commission-stage-version-sequence-audit':e,'art-edition-number-delivery-audit':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
