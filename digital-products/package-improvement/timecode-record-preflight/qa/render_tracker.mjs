import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['timecode-2997-drop-label-index-audit.xlsx',[['drop-label','I5:L8'],['drop-rate','O5:R8'],['drop-claims','U5:W8'],['drop-result','AC5:AG8'],['drop-gates','AH5:AI13'],['drop-boundary','I13:L13'],['drop-boundary-result','AC13:AG13']]],
 ['timecode-three-segment-rational-rounding-drift-audit.xlsx',[['seg-source','I5:J8'],['seg-target','M5:N8'],['seg-count1','Q5:Q8'],['seg-count2','T5:T8'],['seg-count3','W5:W8'],['seg-claims','Z5:AE8'],['seg-result','AK5:AR8'],['seg-zero','AM13:AR13']]]
]){
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));
 for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}
}
