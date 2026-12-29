import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './timecode-2997-drop-label-index-audit/index.mjs';
import {run as f1} from './timecode-24h-single-rollover-duration-audit/index.mjs';
import {run as f2} from './timecode-three-segment-rational-rounding-drift-audit/index.mjs';
import {run as f3} from './timecode-preserve-count-vs-duration-ratio-audit/index.mjs';
import {run as f4} from './timecode-ndf-nominal-clock-drift-audit/index.mjs';
import {run as f5} from './timecode-frame-to-sample-boundary-rational-audit/index.mjs';
const tools={'timecode-2997-drop-label-index-audit':f0,'timecode-24h-single-rollover-duration-audit':f1,'timecode-three-segment-rational-rounding-drift-audit':f2,'timecode-preserve-count-vs-duration-ratio-audit':f3,'timecode-ndf-nominal-clock-drift-audit':f4,'timecode-frame-to-sample-boundary-rational-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
