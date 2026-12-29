import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './repair-accessory-custody-partition-audit/index.mjs';
import {run as f1} from './repair-revised-estimate-line-decision-crosswalk/index.mjs';
import {run as f2} from './repair-two-receipt-hold-release-closure/index.mjs';
import {run as f3} from './repair-two-ticket-reservation-release-closure/index.mjs';
import {run as f4} from './repair-replacement-serial-alias-lineage-audit/index.mjs';
import {run as f5} from './repair-two-wait-reason-exclusive-clock-audit/index.mjs';
const tools={'repair-accessory-custody-partition-audit':f0,'repair-revised-estimate-line-decision-crosswalk':f1,'repair-two-receipt-hold-release-closure':f2,'repair-two-ticket-reservation-release-closure':f3,'repair-replacement-serial-alias-lineage-audit':f4,'repair-two-wait-reason-exclusive-clock-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
