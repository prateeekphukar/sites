import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './study-planned-vs-actual-anchor-review-drift-audit/index.mjs';
import {run as f1} from './study-deadline-backward-spacing-slack-audit/index.mjs';
import {run as f2} from './study-three-item-indivisible-capacity-mask-audit/index.mjs';
import {run as f3} from './study-two-day-fifo-review-backlog-cohort-audit/index.mjs';
import {run as f4} from './study-week-mask-eligible-day-offset-audit/index.mjs';
import {run as f5} from './study-six-position-topic-run-transition-audit/index.mjs';
const tools={'study-planned-vs-actual-anchor-review-drift-audit':f0,'study-deadline-backward-spacing-slack-audit':f1,'study-three-item-indivisible-capacity-mask-audit':f2,'study-two-day-fifo-review-backlog-cohort-audit':f3,'study-week-mask-eligible-day-offset-audit':f4,'study-six-position-topic-run-transition-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
