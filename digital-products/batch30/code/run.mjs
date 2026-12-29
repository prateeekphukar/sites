import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './puzzle-crossword-shared-start-number-audit/index.mjs';
import {run as f1} from './puzzle-crossword-intersection-letter-audit/index.mjs';
import {run as f2} from './puzzle-wordsearch-exact-occurrence-audit/index.mjs';
import {run as f3} from './puzzle-scramble-letter-multiplicity-audit/index.mjs';
import {run as f4} from './puzzle-bingo-pair-overlap-budget/index.mjs';
import {run as f5} from './puzzle-mini-sudoku-key-consistency-audit/index.mjs';
const tools={'puzzle-crossword-shared-start-number-audit':f0,'puzzle-crossword-intersection-letter-audit':f1,'puzzle-wordsearch-exact-occurrence-audit':f2,'puzzle-scramble-letter-multiplicity-audit':f3,'puzzle-bingo-pair-overlap-budget':f4,'puzzle-mini-sudoku-key-consistency-audit':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
