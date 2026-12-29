import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './archive-accession-range-disposition-coverage/index.mjs';
import {run as f1} from './archive-multipart-parent-ordinal-coverage/index.mjs';
import {run as f2} from './archive-finding-aid-folder-version-crosswalk/index.mjs';
import {run as f3} from './genealogy-source-root-lineage-audit/index.mjs';
import {run as f4} from './genealogy-search-window-union-coverage/index.mjs';
import {run as f5} from './genealogy-assertion-variant-review-evidence/index.mjs';
const tools={'archive-accession-range-disposition-coverage':f0,'archive-multipart-parent-ordinal-coverage':f1,'archive-finding-aid-folder-version-crosswalk':f2,'genealogy-source-root-lineage-audit':f3,'genealogy-search-window-union-coverage':f4,'genealogy-assertion-variant-review-evidence':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
