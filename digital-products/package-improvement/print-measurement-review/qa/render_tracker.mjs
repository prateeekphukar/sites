import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['print-raster-effective-density-check.xlsx',[['density-input','E5:K9'],['density-result','M5:P10'],['density-holds','M10:P16']]],
 ['print-page-trim-bleed-margin-reconcile.xlsx',[['bleed-req','G5:M9'],['bleed-coord','N5:U9'],['bleed-measured','W5:AB9'],['bleed-deficit','AC5:AG10'],['bleed-holds','AC10:AG16']]]
]){
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));
 for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}
}
