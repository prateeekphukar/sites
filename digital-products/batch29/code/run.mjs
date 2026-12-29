import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './academic-drop-normalized-score-exclusion-audit/index.mjs';
import {run as f1} from './academic-remaining-point-target-feasibility/index.mjs';
import {run as f2} from './academic-attempt-selection-cap-reconcile/index.mjs';
import {run as f3} from './academic-status-conditioned-point-population/index.mjs';
import {run as f4} from './academic-explicit-late-step-deduction-reconcile/index.mjs';
import {run as f5} from './academic-repeat-credit-quality-point-reconcile/index.mjs';
const tools={'academic-drop-normalized-score-exclusion-audit':f0,'academic-remaining-point-target-feasibility':f1,'academic-attempt-selection-cap-reconcile':f2,'academic-status-conditioned-point-population':f3,'academic-explicit-late-step-deduction-reconcile':f4,'academic-repeat-credit-quality-point-reconcile':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
