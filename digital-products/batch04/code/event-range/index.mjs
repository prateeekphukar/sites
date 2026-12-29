import {object,str,array} from '../common.mjs';
/** Require an explicit UTC or numeric offset timestamp; display exact instants in IANA zones. */
function parseExplicit(value,label) {
  str(value,label,40);
  const m=/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})(Z|[+-]\d{2}:\d{2})$/.exec(value);
  if(!m) throw new Error(label+' must use YYYY-MM-DDTHH:mm:ssZ or numeric offset');
  const [,y,mo,d,h,mi,s,off]=m, parts=[y,mo,d,h,mi,s].map(Number);
  const [Y,M,D,H,I,S]=parts;
  if(Y<1900||Y>9999||M<1||M>12||D<1||D>31||H>23||I>59||S>59) throw new Error(label+' components out of range');
  const wall=new Date(Date.UTC(Y,M-1,D,H,I,S));
  if(wall.getUTCFullYear()!==Y||wall.getUTCMonth()!==M-1||wall.getUTCDate()!==D) throw new Error(label+' invalid calendar date');
  let offset=0;
  if(off!=='Z'){
    const oh=Number(off.slice(1,3)), om=Number(off.slice(4));
    if(oh>14||om>59||(oh===14&&om>0)||off==='-00:00') throw new Error(label+' invalid or unknown offset');
    offset=(oh*60+om)*(off[0]==='+'?1:-1);
  }
  const instant=new Date(wall.getTime()-offset*60000);
  if(instant.getUTCFullYear()<1900||instant.getUTCFullYear()>9999) throw new Error(label+' instant outside supported year range');
  return instant;
}
function display(date,zone) {
  let fmt;
  try { fmt=new Intl.DateTimeFormat('en-GB',{timeZone:zone,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23',timeZoneName:'longOffset'}); }
  catch { throw new Error('unsupported IANA zone: '+zone); }
  const p=Object.fromEntries(fmt.formatToParts(date).filter(x=>x.type!=='literal').map(x=>[x.type,x.value]));
  return {localDate:p.year+'-'+p.month+'-'+p.day,localTime:p.hour+':'+p.minute+':'+p.second,offsetLabel:p.timeZoneName};
}
export function run(input){
  const {start,end,zones}=object(input);
  const a=parseExplicit(start,'start'), b=parseExplicit(end,'end');
  if(b<=a) throw new Error('end must be later than start');
  const seen=new Set();
  const local=array(zones,'zones',25).map(zone=>{
    str(zone,'zone',100);
    if(zone!=='UTC' && !/^[A-Za-z_]+(?:\/[A-Za-z0-9_+.-]+)+$/.test(zone)) throw new Error('zone must be UTC or IANA zone');
    if(seen.has(zone)) throw new Error('duplicate zone');
    seen.add(zone);
    const start=display(a,zone),end=display(b,zone);
    return {zone,start,end,crossesLocalDate:start.localDate!==end.localDate};
  });
  return {startUtc:a.toISOString(),endUtc:b.toISOString(),durationSeconds:(b-a)/1000,local};
}
