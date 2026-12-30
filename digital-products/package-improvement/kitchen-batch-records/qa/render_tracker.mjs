import fs from 'node:fs/promises';import path from 'node:path';import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['recipe-yield-proportion-scale.xlsx',[['scale-yield','D5:I8'],['scale-qty','J5:M8'],['scale-output','N5:P9'],['scale-held','N10:P16']]],
 ['kitchen-batch-observed-yield-variance.xlsx',[['yield-plan','C5:G8'],['yield-obs','H5:L8'],['yield-output','M5:O9'],['yield-held','M10:O16']]]
]){const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}}
