import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
for(const [file,parts] of [
 ['manuscript-chapter-revision-word-count-reconcile.xlsx',[['chapter-key','B5:H9'],['chapter-actual','M5:O9'],['chapter-result','P5:U9'],['chapter-held','P10:U15']]],
 ['manuscript-cross-reference-target-coverage-audit.xlsx',[['cross-target-occurrence','D5:I9'],['cross-observed','J5:O9'],['cross-result','P5:R9'],['cross-stale','P10:R13'],['cross-duplicate','D14:I18']]]
]){
 const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'buyer/02-worked-examples',file)));
 for(const [name,range] of parts){const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)}
}
