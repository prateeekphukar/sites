import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './club-two-leg-swapped-side-aggregate-audit/index.mjs';
import {run as f1} from './club-tied-trio-mini-table-audit/index.mjs';
import {run as f2} from './club-shared-competition-rank-reconcile/index.mjs';
import {run as f3} from './club-semifinal-final-participant-provenance/index.mjs';
import {run as f4} from './club-three-team-bye-round-partition-audit/index.mjs';
import {run as f5} from './club-four-player-rotating-partner-audit/index.mjs';
const tools={'club-two-leg-swapped-side-aggregate-audit':f0,'club-tied-trio-mini-table-audit':f1,'club-shared-competition-rank-reconcile':f2,'club-semifinal-final-participant-provenance':f3,'club-three-team-bye-round-partition-audit':f4,'club-four-player-rotating-partner-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
