import {statSync,readFileSync} from 'node:fs';
import {run as meetingAgenda} from './meeting-agenda/index.mjs';
import {run as eventRange} from './event-range/index.mjs';
import {run as filenamePreview} from './filename-preview/index.mjs';
import {run as contrastCheck} from './contrast-check/index.mjs';
import {run as textMetrics} from './text-metrics/index.mjs';
import {run as linkReview} from './link-review/index.mjs';
const commands={'meeting-agenda':meetingAgenda,'event-range':eventRange,'filename-preview':filenamePreview,'contrast-check':contrastCheck,'text-metrics':textMetrics,'link-review':linkReview};
try {
  const [command,file,...extra]=process.argv.slice(2);
  if(!Object.hasOwn(commands,command)||!file||extra.length) throw new Error('Usage: node run.mjs <'+Object.keys(commands).join('|')+'> <input.json>');
  const info=statSync(file);
  if(!info.isFile()||info.size>1_000_000) throw new Error('Input must be an explicit ordinary file no larger than 1 MB');
  const buffer=readFileSync(file);
  if(buffer.length>1_000_000) throw new Error('Input is too large');
  const data=JSON.parse(buffer.toString('utf8'));
  console.log(JSON.stringify(commands[command](data),null,2));
}catch(error){console.error('Input rejected: '+error.message);process.exitCode=1;}
