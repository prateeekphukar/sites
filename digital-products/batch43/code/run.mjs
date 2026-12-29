import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './booklet-fixed-vs-minimal-signature-padding-audit/index.mjs';
import {run as f1} from './booklet-saddle-sheet-four-position-claim-audit/index.mjs';
import {run as f2} from './booklet-three-section-side-parity-offset-audit/index.mjs';
import {run as f3} from './booklet-three-leaf-two-pass-permutation-audit/index.mjs';
import {run as f4} from './booklet-three-signature-complete-set-yield-audit/index.mjs';
import {run as f5} from './booklet-six-position-visible-folio-prefix-audit/index.mjs';
const tools={'booklet-fixed-vs-minimal-signature-padding-audit':f0,'booklet-saddle-sheet-four-position-claim-audit':f1,'booklet-three-section-side-parity-offset-audit':f2,'booklet-three-leaf-two-pass-permutation-audit':f3,'booklet-three-signature-complete-set-yield-audit':f4,'booklet-six-position-visible-folio-prefix-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
