import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['return-partial-quantity-cumulative-minor-unit-allocation.xlsx',[['original','F5:H8'],['first','J5:M8'],['second','O5:R8'],['status','S5:T8'],['calculated','U5:Z8'],['held','S10:Z12']]],
 ['return-split-tender-origin-cap-audit.xlsx',[['tender-caps','S5:Z7']]]
]){
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));
 for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}
}
