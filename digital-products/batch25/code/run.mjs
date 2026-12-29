import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './manuscript-chapter-revision-word-count-reconcile/index.mjs';
import {run as f1} from './manuscript-cross-reference-target-coverage-audit/index.mjs';
import {run as f2} from './conference-abstract-version-decision-evidence-reconcile/index.mjs';
import {run as f3} from './conference-poster-board-session-assignment-audit/index.mjs';
import {run as f4} from './coffee-blind-sample-code-reveal-reconcile/index.mjs';
import {run as f5} from './coffee-replicate-score-record-coverage-audit/index.mjs';
const tools={'manuscript-chapter-revision-word-count-reconcile':f0,'manuscript-cross-reference-target-coverage-audit':f1,'conference-abstract-version-decision-evidence-reconcile':f2,'conference-poster-board-session-assignment-audit':f3,'coffee-blind-sample-code-reveal-reconcile':f4,'coffee-replicate-score-record-coverage-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
