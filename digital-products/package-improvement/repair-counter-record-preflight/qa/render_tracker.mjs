import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['repair-accessory-custody-partition-audit.xlsx',[['first-intake','I5:L7'],['first-retained','O5:P7'],['second','T5:W7'],['third','AE5:AH7'],['outstanding','AU5:AW8'],['excess','AX5:AZ8'],['totals','BA5:BB8'],['review-state','AS5:AT8'],['held','AS9:BB12']]],
 ['repair-two-receipt-hold-release-closure.xlsx',[['receipt-hold','P5:T7'],['receipt-state','AJ5:AK7'],['receipt-output','AL5:AR7']]]
]){
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));
 for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}
}
