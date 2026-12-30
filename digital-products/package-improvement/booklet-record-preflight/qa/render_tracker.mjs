import fs from 'node:fs/promises';import path from 'node:path';import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['booklet-fixed-vs-minimal-signature-padding-audit.xlsx',[['pad-p','I5:I8'],['pad-s','L5:L8'],['pad-claims','O5:W8'],['pad-status','AC5:AD12'],['pad-output1','AE5:AG8'],['pad-output2','AH5:AM8']]],
 ['booklet-saddle-sheet-four-position-claim-audit.xlsx',[['pos-extent','I5:J8'],['pos-k','M5:N8'],['pos-a','Q5:Q8'],['pos-b','T5:T8'],['pos-c','W5:W8'],['pos-d','Z5:Z8'],['pos-result','AH5:AO8'],['pos-holds','AH8:AI12']]]
]){const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}}
