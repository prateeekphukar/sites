import fs from 'node:fs/promises';import path from 'node:path';import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['label-mixed-orientation-row-strip-bound-audit.xlsx',[['strip-input','G5:K9'],['strip-claims','L5:P9'],['strip-pure','X5:AA9'],['strip-candidates','AI5:AO9'],['strip-best','AP5:AS12']]],
 ['label-two-axis-reference-scale-anisotropy-audit.xlsx',[['scale-x','G5:J9'],['scale-y','K5:N9'],['scale-claims','O5:T9'],['scale-state','Z5:AA13'],['scale-calc','AB5:AF9']]]
]){const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}}
