import {statSync,readFileSync} from 'node:fs';
import {run as a} from './product-photo-shot-variant-coverage/index.mjs';
import {run as b} from './photo-selected-export-variant-reconcile/index.mjs';
import {run as c} from './subtitle-cue-interval-conflict-audit/index.mjs';
import {run as d} from './subtitle-localization-cue-mapping-coverage/index.mjs';
import {run as e} from './print-raster-effective-density-check/index.mjs';
import {run as f} from './print-page-trim-bleed-margin-reconcile/index.mjs';
const tools={'product-photo-shot-variant-coverage':a,'photo-selected-export-variant-reconcile':b,'subtitle-cue-interval-conflict-audit':c,'subtitle-localization-cue-mapping-coverage':d,'print-raster-effective-density-check':e,'print-page-trim-bleed-margin-reconcile':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
