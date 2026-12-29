import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './return-order-discount-largest-remainder-audit/index.mjs';
import {run as f1} from './return-partial-quantity-cumulative-minor-unit-allocation/index.mjs';
import {run as f2} from './return-split-tender-origin-cap-audit/index.mjs';
import {run as f3} from './return-linked-ledger-compensation-reference-audit/index.mjs';
import {run as f4} from './return-original-sale-cohort-unit-rate-reconcile/index.mjs';
import {run as f5} from './return-cash-versus-noncash-recovery-reconcile/index.mjs';
const tools={'return-order-discount-largest-remainder-audit':f0,'return-partial-quantity-cumulative-minor-unit-allocation':f1,'return-split-tender-origin-cap-audit':f2,'return-linked-ledger-compensation-reference-audit':f3,'return-original-sale-cohort-unit-rate-reconcile':f4,'return-cash-versus-noncash-recovery-reconcile':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
