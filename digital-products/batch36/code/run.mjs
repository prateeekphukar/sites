import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './sprite-grid-row-major-index-origin-audit/index.mjs';
import {run as f1} from './sprite-trim-pivot-source-reconstruction-audit/index.mjs';
import {run as f2} from './sprite-clockwise-quarter-turn-pixel-coordinate-audit/index.mjs';
import {run as f3} from './sprite-padded-rectangle-disjoint-bounds-audit/index.mjs';
import {run as f4} from './sprite-nine-slice-fixed-edge-center-extent-audit/index.mjs';
import {run as f5} from './sprite-pingpong-endpoint-duration-cycle-audit/index.mjs';
const tools={'sprite-grid-row-major-index-origin-audit':f0,'sprite-trim-pivot-source-reconstruction-audit':f1,'sprite-clockwise-quarter-turn-pixel-coordinate-audit':f2,'sprite-padded-rectangle-disjoint-bounds-audit':f3,'sprite-nine-slice-fixed-edge-center-extent-audit':f4,'sprite-pingpong-endpoint-duration-cycle-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
