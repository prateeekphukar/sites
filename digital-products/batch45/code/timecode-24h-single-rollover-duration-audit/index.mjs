import {hold,expectUnit,matchUnit,receipt,alias,int,bool,claimRecord} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'frame');const ids=new Set,ev=new Set,a=x.start,b=x.end;receipt(a,x,ids,ev);receipt(b,x,ids,ev);matchUnit(a,x);matchUnit(b,x);if(a.mode!=='NDF24'||b.mode!=='NDF24')throw Error('explicit NDF24 required');if(alias(a.label,'start alias')===alias(b.label,'end alias'))throw Error('duplicate label alias');
 const start=int(a.index,0,2073599,'start'),end=int(b.index,0,2073599,'end'),rollover=bool(x.rollover,'rollover');if(rollover!==(end<start))throw Error('rollover contradicts index order');
 const normEnd=end+(rollover?2073600:0),exclusive=normEnd-start,inclusive=exclusive+1,actual={normEnd,exclusive,inclusive},c=claimRecord(x.claims,x,ids,ev),claims={};for(const k of Object.keys(actual))claims[k]=int(c[k],0,4147199,'claimed '+k);const mismatches=Object.keys(actual).filter(k=>actual[k]!==claims[k]);return {status:mismatches.length?'held':'complete',actual,claims,mismatches}
})}
