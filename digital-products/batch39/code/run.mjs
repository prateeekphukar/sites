import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './floral-loss-basis-grossup-vs-additive-audit/index.mjs';
import {run as f1} from './floral-two-bunch-size-bounded-cover-claim-audit/index.mjs';
import {run as f2} from './floral-two-variety-zero-remainder-cycle-audit/index.mjs';
import {run as f3} from './floral-integer-substitution-ratio-residual-audit/index.mjs';
import {run as f4} from './floral-balanced-stem-count-quotient-remainder-audit/index.mjs';
import {run as f5} from './floral-two-role-flex-pool-coverage-bound-audit/index.mjs';
const tools={'floral-loss-basis-grossup-vs-additive-audit':f0,'floral-two-bunch-size-bounded-cover-claim-audit':f1,'floral-two-variety-zero-remainder-cycle-audit':f2,'floral-integer-substitution-ratio-residual-audit':f3,'floral-balanced-stem-count-quotient-remainder-audit':f4,'floral-two-role-flex-pool-coverage-bound-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
