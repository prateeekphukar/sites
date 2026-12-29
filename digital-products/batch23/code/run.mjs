import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './video-ingest-media-card-clip-coverage/index.mjs';
import {run as f1} from './video-edit-source-range-duration-reconcile/index.mjs';
import {run as f2} from './collectible-card-binder-pocket-occupancy-audit/index.mjs';
import {run as f3} from './collectible-card-set-variant-copy-coverage/index.mjs';
import {run as f4} from './assessment-rubric-criterion-record-coverage/index.mjs';
import {run as f5} from './gradebook-category-weight-allocation-audit/index.mjs';
const tools={'video-ingest-media-card-clip-coverage':f0,'video-edit-source-range-duration-reconcile':f1,'collectible-card-binder-pocket-occupancy-audit':f2,'collectible-card-set-variant-copy-coverage':f3,'assessment-rubric-criterion-record-coverage':f4,'gradebook-category-weight-allocation-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
