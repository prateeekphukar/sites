import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['salon-two-resource-grid-slot-intersection-audit.xlsx',[['grid-staff','I5:J8'],['grid-station','M5:N8'],['grid-def','Q5:S8'],['grid-state','AF5:AL8'],['grid-zero','AH12:AL13'],['grid-zero-claim','X12:Z13']]],
 ['cancelled-slot-waitlist-match.xlsx',[['waitlist-slot','F5:I7'],['waitlist-candidate','N5:T7']]]
]){
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));
 for(const [name,range] of parts){
  const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});
  await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)
 }
}
