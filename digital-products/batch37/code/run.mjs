import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './signage-periodic-slot-complete-play-window-audit/index.mjs';
import {run as f1} from './signage-unequal-slot-airtime-denominator-audit/index.mjs';
import {run as f2} from './signage-nested-playlist-multiplicity-duration-audit/index.mjs';
import {run as f3} from './signage-daypart-priority-partition-audit/index.mjs';
import {run as f4} from './signage-cycle-phase-circular-distance-audit/index.mjs';
import {run as f5} from './signage-counter-generation-reset-delta-audit/index.mjs';
const tools={'signage-periodic-slot-complete-play-window-audit':f0,'signage-unequal-slot-airtime-denominator-audit':f1,'signage-nested-playlist-multiplicity-duration-audit':f2,'signage-daypart-priority-partition-audit':f3,'signage-cycle-phase-circular-distance-audit':f4,'signage-counter-generation-reset-delta-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
