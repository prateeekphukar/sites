import {statSync,readFileSync} from 'node:fs';
import {run as a} from './workout-planned-set-record-coverage/index.mjs';
import {run as b} from './workout-external-load-volume-reconcile/index.mjs';
import {run as c} from './travel-booking-revision-field-reconcile/index.mjs';
import {run as d} from './travel-accommodation-night-coverage-audit/index.mjs';
import {run as e} from './wardrobe-outfit-item-availability-audit/index.mjs';
import {run as f} from './wardrobe-item-wear-day-count-reconcile/index.mjs';
const tools={'workout-planned-set-record-coverage':a,'workout-external-load-volume-reconcile':b,'travel-booking-revision-field-reconcile':c,'travel-accommodation-night-coverage-audit':d,'wardrobe-outfit-item-availability-audit':e,'wardrobe-item-wear-day-count-reconcile':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
