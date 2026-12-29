import {object,str,array} from '../common.mjs';
/** User-supplied basename plan only. No filesystem operations or overwrite advice. */
const key=s=>s.normalize('NFC').toLowerCase();
function validBasename(s,name){
  str(s,name,400);
  if(/[\/\\]/.test(s)||s==='.'||s==='..') throw new Error(name+' must be a basename, not a path');
  return s;
}
function candidate(name){
  let proposed=name.normalize('NFC').trim().replace(/[\p{Cc}\p{Cf}<>:"|?*]/gu,'_').replace(/\s+/gu,'_').replace(/[. ]+$/,'');
  if(!proposed||proposed==='.'||proposed==='..') proposed='unnamed';
  const stem=proposed.split('.')[0].trim().toUpperCase();
  if(/^(?:CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])$/.test(stem)) proposed='_'+proposed;
  return proposed;
}
export function run(input){
  const {names,occupied=[]}=object(input);
  if(!Array.isArray(occupied)||occupied.length>500) throw new Error('occupied must be an array of up to 500 unrelated filenames');
  const occupiedKeys=new Set(occupied.map(x=>key(validBasename(x,'occupied name'))));
  const plans=array(names,'names').map(source=>{
    validBasename(source,'name');
    const proposed=candidate(source);
    const flags=[];
    if(Buffer.byteLength(proposed,'utf8')>240) flags.push('candidate-too-long');
    if(occupiedKeys.has(key(proposed))) flags.push('occupied-target');
    if(source!==proposed && key(source)===key(proposed)) flags.push('case-or-normalization-only');
    return {source,proposed,changed:source!==proposed,flags};
  });
  const seen=new Map(), sourceCount=new Map();
  for(const p of plans) { seen.set(key(p.proposed),(seen.get(key(p.proposed))||0)+1);sourceCount.set(key(p.source),(sourceCount.get(key(p.source))||0)+1); }
  for(const p of plans){
    if(seen.get(key(p.proposed))>1) p.flags.push('candidate-collision');
    if(sourceCount.get(key(p.source))>1) p.flags.push('source-ambiguous');
    if(p.changed&&sourceCount.has(key(p.proposed))&&key(p.source)!==key(p.proposed)) p.flags.push('target-is-another-source');
    p.reviewRequired=p.flags.length>0;
  }
  return {mode:'preview-only',total:plans.length,changed:plans.filter(p=>p.changed).length,reviewRequired:plans.filter(p=>p.reviewRequired).length,plans,caution:'Only a conservative review heuristic; no files inspected or changed.'};
}
