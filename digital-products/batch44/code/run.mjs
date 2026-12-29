import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './salon-three-phase-staff-vs-station-occupancy-audit/index.mjs';
import {run as f1} from './salon-two-resource-grid-slot-intersection-audit/index.mjs';
import {run as f2} from './salon-three-request-distinct-station-matching-audit/index.mjs';
import {run as f3} from './salon-three-service-precedence-parallel-span-audit/index.mjs';
import {run as f4} from './salon-duration-snapshot-override-precedence-audit/index.mjs';
import {run as f5} from './salon-three-addon-included-minute-closure-audit/index.mjs';
const tools={'salon-three-phase-staff-vs-station-occupancy-audit':f0,'salon-two-resource-grid-slot-intersection-audit':f1,'salon-three-request-distinct-station-matching-audit':f2,'salon-three-service-precedence-parallel-span-audit':f3,'salon-duration-snapshot-override-precedence-audit':f4,'salon-three-addon-included-minute-closure-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
