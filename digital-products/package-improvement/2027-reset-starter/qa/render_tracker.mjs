import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['2027-resolution-milestones.xlsx',[['goal','A5:G6']]],
 ['weekly-habit-scorecard.xlsx',[['habit','A5:F6']]],
 ['weekly-time-budget-audit.xlsx',[['time-first-week','A5:F9'],['time-all','A5:F10'],['time-learning','B8:F8']]]
]){
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));
 for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}
}
