import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['parcel-outer-axis-grid-volume-claim-audit.xlsx',[['grid-input','G5:J8'],['grid-claims','K5:M8'],['grid-quantized','U5:W8'],['grid-volumes','X5:Z8'],['grid-state','S5:T8'],['grid-held','S10:Z12']]],
 ['parcel-sorted-snapshot-axis-delta-audit.xlsx',[['snapshot-first','H5:J8'],['snapshot-second','M5:O8'],['snapshot-tolerance','Q5:V8'],['snapshot-delta','AJ5:AN8'],['snapshot-state','AB5:AC8']]]
]){
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));
 for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}
}
