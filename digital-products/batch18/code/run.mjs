import {statSync,readFileSync} from 'node:fs';
import {run as a} from './music-practice-tempo-condition-evidence/index.mjs';
import {run as b} from './music-recital-running-order-duration-audit/index.mjs';
import {run as c} from './podcast-chapter-marker-version-audit/index.mjs';
import {run as d} from './podcast-platform-release-field-reconcile/index.mjs';
import {run as e} from './tabletop-play-session-record-reconcile/index.mjs';
import {run as f} from './tabletop-round-score-total-evidence/index.mjs';
const tools={'music-practice-tempo-condition-evidence':a,'music-recital-running-order-duration-audit':b,'podcast-chapter-marker-version-audit':c,'podcast-platform-release-field-reconcile':d,'tabletop-play-session-record-reconcile':e,'tabletop-round-score-total-evidence':f};
try {
 const [command,file,...extra]=process.argv.slice(2);
 if(!Object.hasOwn(tools,command)||!file||extra.length)throw Error('Usage: node run.mjs <'+Object.keys(tools).join('|')+'> <input.json>');
 const info=statSync(file);if(!info.isFile()||info.size>1000000)throw Error('Explicit input file ≤1 MB required');
 const buffer=readFileSync(file);if(buffer.length>1000000)throw Error('Input too large');
 console.log(JSON.stringify(tools[command](JSON.parse(buffer.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1}
