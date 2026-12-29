import {readFileSync,statSync} from 'node:fs';
import {run as f0} from './stitch-fabric-count-asymmetric-margin-fit/index.mjs';
import {run as f1} from './stitch-two-project-color-deficit-rounding/index.mjs';
import {run as f2} from './stitch-continuous-strand-remnant-bundle-capacity/index.mjs';
import {run as f3} from './stitch-chart-page-rectangular-overlap-union/index.mjs';
import {run as f4} from './stitch-chart-center-half-cell-parity/index.mjs';
import {run as f5} from './stitch-thread-lot-single-source-capacity/index.mjs';
const tools={'stitch-fabric-count-asymmetric-margin-fit':f0,'stitch-two-project-color-deficit-rounding':f1,'stitch-continuous-strand-remnant-bundle-capacity':f2,'stitch-chart-page-rectangular-overlap-union':f3,'stitch-chart-center-half-cell-parity':f4,'stitch-thread-lot-single-source-capacity':f5};
try{const [slug,path,...extra]=process.argv.slice(2);if(!Object.hasOwn(tools,slug)||!path||extra.length)throw Error('Usage: node run.mjs <family ID> input.json');if(!statSync(path).isFile()||statSync(path).size>1000000)throw Error('input must be a file ≤1 MB');console.log(JSON.stringify(tools[slug](JSON.parse(readFileSync(path,'utf8'))),null,2))}catch(e){console.error(e.message);process.exitCode=1}
