import {object,arr,row,id,bool,date,optText,one,groups,duplicateSet,tuple,pct} from '../common.mjs';
export function run(input){
 object(input);const start=date(input.periodStart,'period start'),end=date(input.periodEndExclusive,'period end');if(start>=end)throw Error('period must be nonempty');
 const parse=x=>({sourceId:id(x.sourceId),partitionId:id(x.partitionId),start:date(x.start,'slice start'),end:date(x.end,'slice end')});
 const expected=arr(input.expected,'expected').map(x=>{row(x);const p=parse(x);if(p.start>=p.end)throw Error('invalid expected period');return {...p,required:bool(x.required,'required')}});
 const received=arr(input.received,'received').map(x=>{row(x);const p=parse(x);if(p.start>=p.end)throw Error('invalid observed period');return {...p,recordId:id(x.recordId),state:one(x.state,['confirmed','unknown','failed'],'state'),evidence:optText(x.evidence,'evidence'),checksum:optText(x.checksum,'checksum')}});
 const key=x=>tuple(x.sourceId,x.partitionId,x.start,x.end),inside=x=>x.start>=start&&x.end<=end;
 const eg=groups(expected,key),rg=groups(received,key),dups=duplicateSet(received,x=>x.recordId),refs=duplicateSet(received.filter(x=>x.evidence),x=>x.evidence);
 const rows=[...eg].map(([k,es])=>{
  const e=es[0],rs=rg.get(k)||[],reason=[];
  if(es.length!==1)reason.push('duplicate-expected-key');
  if(!inside(e))reason.push('expected-out-of-period');
  if(!rs.length)reason.push('missing-slice');
  if(rs.length>1)reason.push('duplicate-slice');
  if(rs.some(x=>dups.has(x.recordId)))reason.push('duplicate-record-id');
  if(rs.some(x=>x.evidence&&refs.has(x.evidence)))reason.push('duplicate-evidence');
  if(rs.some(x=>x.state!=='confirmed'))reason.push('unconfirmed-slice');
  if(rs.some(x=>!x.evidence||!x.checksum))reason.push('missing-reference-or-checksum');
  if(new Set(rs.map(x=>x.checksum)).size>1)reason.push('conflicting-checksum');
  return {sourceId:e.sourceId,partitionId:e.partitionId,start:e.start,end:e.end,required:es.length===1?e.required:null,status:reason.length?'hold':'covered-recorded',reasons:reason};
 });
 const required=rows.filter(x=>x.required!==false),covered=required.filter(x=>x.status==='covered-recorded').length,unexpected=received.filter(x=>!eg.has(key(x))).map(x=>({recordId:x.recordId,status:inside(x)?'unexpected-key':'out-of-period'}));
 return {rows,requiredCount:required.length,requiredCovered:covered,coveragePercent:pct(covered,required.length),unexpected,gate:required.length&&covered===required.length&&!unexpected.length?'review-ready':'hold',notice:'Coverage of supplied expected partition keys only. Checksums are supplied labels, not file hashes recomputed by this program.'};
}
