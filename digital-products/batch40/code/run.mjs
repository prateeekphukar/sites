import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './label-mixed-orientation-row-strip-bound-audit/index.mjs';
import {run as f1} from './label-staggered-circle-pitch-clearance-count-audit/index.mjs';
import {run as f2} from './label-two-axis-reference-scale-anisotropy-audit/index.mjs';
import {run as f3} from './label-two-rectangle-overlap-union-area-audit/index.mjs';
import {run as f4} from './label-two-anchor-translation-consistency-audit/index.mjs';
import {run as f5} from './label-clockwise-quarter-turn-rectangle-coordinate-audit/index.mjs';
const tools={'label-mixed-orientation-row-strip-bound-audit':f0,'label-staggered-circle-pitch-clearance-count-audit':f1,'label-two-axis-reference-scale-anisotropy-audit':f2,'label-two-rectangle-overlap-union-area-audit':f3,'label-two-anchor-translation-consistency-audit':f4,'label-clockwise-quarter-turn-rectangle-coordinate-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
