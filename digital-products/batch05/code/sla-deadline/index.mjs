import {object,int,arr,string} from '../common.mjs';
function parse(s,key){
  string(s,key,30);
  const m=/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(Z|[+-]\d{2}:\d{2})$/.exec(s);
  if(!m)throw new Error(key+' must be YYYY-MM-DDTHH:mmZ or numeric offset');
  const [,Y,M,D,H,I,off]=m, [y,mo,d,h,i]=[Y,M,D,H,I].map(Number);
  if(y<1900||y>9999||mo<1||mo>12||d<1||d>31||h>23||i>59)throw new Error(key+' date/time out of range');
  const wall=new Date(Date.UTC(y,mo-1,d,h,i));
  if(wall.getUTCFullYear()!==y||wall.getUTCMonth()!==mo-1||wall.getUTCDate()!==d)throw new Error(key+' invalid date');
  let offset=0;
  if(off!=='Z'){
    const oh=Number(off.slice(1,3)),om=Number(off.slice(4));
    if(oh>14||om>59||(oh===14&&om>0)||off==='-00:00')throw new Error(key+' unsupported or unknown offset');
    offset=(oh*60+om)*(off[0]==='+'?1:-1);
  }
  const instant=wall.getTime()/60000-offset;
  const utc=new Date(instant*60000).getUTCFullYear();
  if(utc<1900||utc>9999)throw new Error(key+' UTC instant outside supported year range');
  return instant;
}
const iso=m=>new Date(m*60000).toISOString();
export function run(input){
  const {start,businessMinutes,workingBlocks}=object(input),first=parse(start,'start');
  int(businessMinutes,1,525600,'businessMinutes');
  const blocks=arr(workingBlocks,'workingBlocks',0,500).map((x,i)=>{
    object(x,'working block');
    const a=parse(x.start,'block '+(i+1)+' start'),b=parse(x.end,'block '+(i+1)+' end');
    if(b<=a)throw new Error('each block end must be later than its start');
    return {a,b};
  }).sort((a,b)=>a.a-b.a);
  for(let i=1;i<blocks.length;i++)if(blocks[i].a<blocks[i-1].b)throw new Error('working blocks overlap; fix source rather than double-count');
  let remaining=businessMinutes;
  const allocation=[];
  for(const block of blocks){
    const a=Math.max(first,block.a);
    if(a>=block.b)continue;
    const used=Math.min(block.b-a,remaining),stop=a+used;
    allocation.push({fromUtc:iso(a),toUtc:iso(stop),minutes:used});
    remaining-=used;
    if(!remaining)return {status:'calculated-from-supplied-blocks',startUtc:iso(first),businessMinutes,deadlineUtc:iso(stop),allocation,note:'Not a live calendar or contractual SLA determination. Supplied working blocks control the result.'};
  }
  return {status:'insufficient-working-blocks',startUtc:iso(first),businessMinutes,deadlineUtc:null,remainingMinutes:remaining,allocation,note:'Add verified working blocks; no future hours or holiday schedule inferred.'};
}
