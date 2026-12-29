import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './renovation-room-finish-selection-order-reconcile/index.mjs';
import {run as f1} from './renovation-room-finish-allowance-reconcile/index.mjs';
import {run as f2} from './craft-market-booth-session-assignment-audit/index.mjs';
import {run as f3} from './craft-market-stock-carryback-reconcile/index.mjs';
import {run as f4} from './library-physical-copy-loan-interval-audit/index.mjs';
import {run as f5} from './library-renewal-due-date-chain-audit/index.mjs';
const tools={'renovation-room-finish-selection-order-reconcile':f0,'renovation-room-finish-allowance-reconcile':f1,'craft-market-booth-session-assignment-audit':f2,'craft-market-stock-carryback-reconcile':f3,'library-physical-copy-loan-interval-audit':f4,'library-renewal-due-date-chain-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
