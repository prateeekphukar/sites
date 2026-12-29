import {statSync,readFileSync} from 'node:fs';
import {run as a} from './box-fit/index.mjs';
import {run as b} from './landed-tiers/index.mjs';
import {run as c} from './sku-checksum/index.mjs';
import {run as d} from './sla-deadline/index.mjs';
import {run as e} from './acceptance-evidence/index.mjs';
const commands={'box-fit':a,'landed-tiers':b,'sku-checksum':c,'sla-deadline':d,'acceptance-evidence':e};
try{
  const [command,file,...extra]=process.argv.slice(2);
  if(!Object.hasOwn(commands,command)||!file||extra.length)throw new Error('Usage: node run.mjs <'+Object.keys(commands).join('|')+'> <input.json>');
  const info=statSync(file);
  if(!info.isFile()||info.size>1_000_000)throw new Error('Input must be an explicit ordinary file ≤1 MB');
  const data=readFileSync(file);
  if(data.length>1_000_000)throw new Error('Input too large');
  console.log(JSON.stringify(commands[command](JSON.parse(data.toString('utf8'))),null,2));
}catch(e){console.error('Input rejected: '+e.message);process.exitCode=1;}
