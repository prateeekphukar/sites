import fs from 'node:fs/promises';import path from 'node:path';import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['trip-expense-explicit-share-reconcile.xlsx',[['shares-amount','D5:F9'],['shares-input','G5:L9'],['shares-result','N5:Q9'],['shares-held','N10:Q16']]],
 ['trip-settlement-record-balance-reconcile.xlsx',[['settle-opening','A5:E8'],['settle-transfer','F5:J12'],['settle-status','K5:L17']]]
]){const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}}
