import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './quilt-block-grid-checkerboard-parity-audit/index.mjs';
import {run as f1} from './quilt-sashing-segment-cornerstone-count-audit/index.mjs';
import {run as f2} from './quilt-sequential-border-dimension-provenance/index.mjs';
import {run as f3} from './quilt-backing-panel-join-overlap-axis-audit/index.mjs';
import {run as f4} from './quilt-binding-closed-loop-join-length-reconcile/index.mjs';
import {run as f5} from './quilt-precut-bundle-integer-yield-reconcile/index.mjs';
const tools={'quilt-block-grid-checkerboard-parity-audit':f0,'quilt-sashing-segment-cornerstone-count-audit':f1,'quilt-sequential-border-dimension-provenance':f2,'quilt-backing-panel-join-overlap-axis-audit':f3,'quilt-binding-closed-loop-join-length-reconcile':f4,'quilt-precut-bundle-integer-yield-reconcile':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
