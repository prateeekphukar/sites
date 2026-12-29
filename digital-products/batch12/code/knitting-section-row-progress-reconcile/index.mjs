import {object,row,arr,id,int,optText,one,groups,duplicateSet,pct} from '../common.mjs';
export function run(input){
 object(input);
 const sections=arr(input.sections,'sections').map(x=>{row(x);return {sectionId:id(x.sectionId),revision:id(x.revision),startRow:int(x.startRow,1,1000000000,'required start row'),endRow:int(x.endRow,1,1000000000,'required end row'),recordStatus:one(x.recordStatus,['recorded','explicit-none','unknown'],'record status'),reference:optText(x.reference,'section evidence')}});
 const records=arr(input.ranges,'ranges').map(x=>{row(x);return {recordId:id(x.recordId),sectionId:id(x.sectionId),revision:id(x.revision),startRow:int(x.startRow,1,1000000000,'completed start row'),endRow:int(x.endRow,1,1000000000,'completed end row'),reference:optText(x.reference,'completion evidence')}});
 const sg=groups(sections,x=>x.sectionId),rg=groups(records,x=>x.sectionId),dups=duplicateSet(records,x=>x.recordId),refs=duplicateSet(records.filter(x=>x.reference),x=>x.reference);
 const rows=[...sg].map(([sectionId,ss])=>{
  const s=ss[0],rs=(rg.get(sectionId)||[]).slice().sort((a,b)=>a.startRow-b.startRow||a.endRow-b.endRow),r=[];
  if(ss.length!==1)r.push('duplicate-section');
  if(s.startRow>s.endRow||!s.reference)r.push('required-range-not-evidenced');
  if(s.recordStatus==='unknown')r.push('progress-unknown');
  if(s.recordStatus==='explicit-none'&&rs.length||s.recordStatus==='recorded'&&!rs.length)r.push('progress-status-conflict');
  if(rs.some(x=>dups.has(x.recordId)))r.push('duplicate-range-record');
  if(rs.some(x=>x.reference&&refs.has(x.reference)))r.push('duplicate-range-reference');
  if(rs.some(x=>!x.reference))r.push('range-not-evidenced');
  if(rs.some(x=>x.revision!==s.revision))r.push('section-revision-mismatch');
  if(rs.some(x=>x.startRow>x.endRow||x.startRow<s.startRow||x.endRow>s.endRow))r.push('completed-range-invalid-or-out-of-bounds');
  let furthest=-Infinity,overlap=false;
  for(const x of rs){if(x.startRow<=furthest)overlap=true;furthest=Math.max(furthest,x.endRow)}
  if(overlap)r.push('completed-ranges-overlap');
  const total=ss.length===1&&s.startRow<=s.endRow?s.endRow-s.startRow+1:null;
  let completed=null,gaps=[];
  if(!r.length){
   completed=0;let next=s.startRow;
   for(const x of rs){if(x.startRow>next)gaps.push({startRow:next,endRow:x.startRow-1});completed+=x.endRow-x.startRow+1;next=x.endRow+1}
   if(next<=s.endRow)gaps.push({startRow:next,endRow:s.endRow});
  }
  return {sectionId,revision:s.revision,status:r.length?'hold':completed===total?'required-rows-recorded':'incomplete-recorded',requiredRows:total,completedRows:completed,progressPercent:completed===null?null:pct(completed,total),gaps:r.length?null:gaps,reasons:r};
 });
 return {rows,unmatchedRangeIds:records.filter(x=>!sg.has(x.sectionId)).map(x=>x.recordId),notice:'Inclusive recorded row ranges against supplied section revision only; no knitting pattern, fit or craft instructions.'};
}
