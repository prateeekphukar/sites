import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=process.argv[2];
const w=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(p,'qa/chapter-cached-display-only.xlsx')));
for(const [name,range] of [['chapter-result-cached','P5:U9'],['chapter-complete-cached','S5:U9']]){
 const blob=await w.render({sheetName:'Tracker',range,format:'png',scale:1.4});
 await fs.writeFile(path.join(p,'qa',name+'.png'),new Uint8Array(await blob.arrayBuffer()));console.log(name)
}
