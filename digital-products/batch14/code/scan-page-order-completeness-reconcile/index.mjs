import {object,arr,id as baseId,int,duplicateSet} from '../common.mjs';
function id(v,k='ID'){const s=baseId(v,k);if(s!==v)throw Error('alias must not have surrounding whitespace');return s}
export function run(input){
 const x=object(input),document=id(x.document),version=id(x.version),expected=int(x.expected,0,500,'expected');
 const pages=arr(x.pages,'pages').map(object),sources=duplicateSet(pages,p=>p.sourceOrdinal),positions=duplicateSet(pages,p=>p.exportPosition),evidence=duplicateSet(pages,p=>p.evidence), seenSource=new Set,seenPosition=new Set,results=[];
 for(const p of pages){let reason=null;try{
 if(p.document!==document||p.version!==version)throw Error('wrong document/version');
 const s=int(p.sourceOrdinal,1,expected,'source ordinal'),t=int(p.exportPosition,1,expected,'export position');
 if(sources.has(s)||positions.has(t)||evidence.has(id(p.evidence)))throw Error('duplicate page/position/evidence');
 seenSource.add(s);seenPosition.add(t);if(s!==t)throw Error('order mismatch');
 }catch(e){reason=e.message}results.push({sourceOrdinal:p.sourceOrdinal??null,exportPosition:p.exportPosition??null,status:reason?'held':'matched',reason})}
 const ordinals=Array.from({length:expected},(_,i)=>i+1),missingSource=ordinals.filter(n=>!seenSource.has(n)),missingPosition=ordinals.filter(n=>!seenPosition.has(n));
 return {document,version,expected,missingSource,missingPosition,results,status:expected===0||missingSource.length||missingPosition.length||results.some(r=>r.status==='held')?'held':'complete'};
}
