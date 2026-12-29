import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples/freelance-time-export-revision-delta-reconcile.xlsx')));
for(const [name,range] of [['revision-segments','L5:Q7']]){
 const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.3});
 await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));
 console.log(name)
}
