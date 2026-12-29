import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './freelance-session-boundary-pause-net-split/index.mjs';
import {run as f1} from './freelance-overlap-exclusive-minute-allocation/index.mjs';
import {run as f2} from './freelance-rounding-level-minute-comparison/index.mjs';
import {run as f3} from './freelance-rate-version-window-minute-split/index.mjs';
import {run as f4} from './freelance-retainer-carry-cohort-expiry-cap/index.mjs';
import {run as f5} from './freelance-time-export-revision-delta-reconcile/index.mjs';
const tools={'freelance-session-boundary-pause-net-split':f0,'freelance-overlap-exclusive-minute-allocation':f1,'freelance-rounding-level-minute-comparison':f2,'freelance-rate-version-window-minute-split':f3,'freelance-retainer-carry-cohort-expiry-cap':f4,'freelance-time-export-revision-delta-reconcile':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
