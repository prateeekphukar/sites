import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './digital-package-portable-path-collision-audit/index.mjs';
import {run as f1} from './digital-package-measured-attachment-byte-budget/index.mjs';
import {run as f2} from './digital-edition-logical-item-format-count-reconcile/index.mjs';
import {run as f3} from './digital-workbook-blank-demo-role-parity-audit/index.mjs';
import {run as f4} from './digital-package-start-node-reachability-audit/index.mjs';
import {run as f5} from './digital-buyer-same-route-capability-conjunction/index.mjs';
const tools={'digital-package-portable-path-collision-audit':f0,'digital-package-measured-attachment-byte-budget':f1,'digital-edition-logical-item-format-count-reconcile':f2,'digital-workbook-blank-demo-role-parity-audit':f3,'digital-package-start-node-reachability-audit':f4,'digital-buyer-same-route-capability-conjunction':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
