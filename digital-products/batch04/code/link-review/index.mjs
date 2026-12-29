import {object,array} from '../common.mjs';
/** Redacted, non-network URL review. Does not decide whether destinations are trustworthy. */
function review(raw,index){
  if(typeof raw!=='string'||!raw||raw.length>4096||/[\p{Cc}\p{Cf}\s\\]/u.test(raw)||/%(?![\da-fA-F]{2})/.test(raw)) return {index,valid:false,reason:'malformed-or-unsupported-characters'};
  if(!/^https?:\/\//i.test(raw)) return {index,valid:false,reason:'http-or-https-required'};
  let u;
  try{u=new URL(raw)}catch{return {index,valid:false,reason:'invalid-url'}}
  if(u.protocol!=='http:'&&u.protocol!=='https:') return {index,valid:false,reason:'http-or-https-required'};
  if(u.username||u.password||/^https?:\/\/[^/?#]*@/i.test(raw)) return {index,valid:false,reason:'embedded-credentials-rejected'};
  const flags=[];
  if(u.protocol==='http:') flags.push('unencrypted-http');
  if(u.hostname.split('.').some(x=>x.startsWith('xn--'))) flags.push('internationalized-host-punycode');
  if(u.hostname==='localhost'||u.hostname.endsWith('.localhost')||u.hostname.startsWith('[')||/^\d+(?:\.\d+){3}$/.test(u.hostname)) flags.push('local-or-numeric-host-review');
  if(u.port) flags.push('explicit-nondefault-port');
  if(u.pathname!=='/') flags.push('path-redacted');
  if(u.search||raw.includes('?')) flags.push('query-redacted');
  if(u.hash||raw.includes('#')) flags.push('fragment-redacted');
  return {index,valid:true,displayOrigin:u.origin,flags};
}
export function run(input){
  const {urls}=object(input);
  const rows=array(urls,'urls').map((raw,i)=>review(raw,i+1));
  return {total:rows.length,parsed:rows.filter(x=>x.valid).length,rejected:rows.filter(x=>!x.valid).length,rows,caution:'No URL was opened or verified. Origin alone is not proof of safety. Path, query and fragment are not output.'};
}
