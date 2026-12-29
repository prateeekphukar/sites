import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './bread-starter-hydration-substitution-equivalence-audit/index.mjs';
import {run as f1} from './bread-total-flour-basis-hydration-salt-audit/index.mjs';
import {run as f2} from './bread-inverse-total-mass-percentage-closure-audit/index.mjs';
import {run as f3} from './bread-flour-class-including-starter-residual-audit/index.mjs';
import {run as f4} from './bread-two-stage-component-conservation-ledger/index.mjs';
import {run as f5} from './bread-feed-ratio-integer-reserve-closure-audit/index.mjs';
const tools={'bread-starter-hydration-substitution-equivalence-audit':f0,'bread-total-flour-basis-hydration-salt-audit':f1,'bread-inverse-total-mass-percentage-closure-audit':f2,'bread-flour-class-including-starter-residual-audit':f3,'bread-two-stage-component-conservation-ledger':f4,'bread-feed-ratio-integer-reserve-closure-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
