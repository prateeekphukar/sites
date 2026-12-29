import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './parcel-outer-axis-grid-volume-claim-audit/index.mjs';
import {run as f1} from './parcel-piece-vs-group-max-claim-audit/index.mjs';
import {run as f2} from './parcel-sorted-axis-length-girth-audit/index.mjs';
import {run as f3} from './parcel-volume-interval-threshold-audit/index.mjs';
import {run as f4} from './parcel-parent-child-gross-aggregation-audit/index.mjs';
import {run as f5} from './parcel-sorted-snapshot-axis-delta-audit/index.mjs';
const tools={'parcel-outer-axis-grid-volume-claim-audit':f0,'parcel-piece-vs-group-max-claim-audit':f1,'parcel-sorted-axis-length-girth-audit':f2,'parcel-volume-interval-threshold-audit':f3,'parcel-parent-child-gross-aggregation-audit':f4,'parcel-sorted-snapshot-axis-delta-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
