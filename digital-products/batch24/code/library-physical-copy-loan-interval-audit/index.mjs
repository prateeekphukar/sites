import {object,records,alias,recordType,logical,groups,duplicateSet,heldCount,date,one,pct} from '../common.mjs';
const day=s=>Date.parse(date(s)+'T00:00:00Z')/86400000,fmt=n=>new Date(n*86400000).toISOString().slice(0,10);
export function run(input){
 const x=object(input),library=alias(x.library),copy=alias(x.copy),revision=alias(x.revision),cutoff=day(x.cutoff);if(x.cutoff==='9999-12-31')throw Error('cutoff must allow next local calendar day');const loans=records(x.loans,'loans'),lg=groups(loans.filter(r=>logical(r,['loan'])),r=>r.loan),li=duplicateSet(loans,r=>r.id),le=duplicateSet(loans,r=>r.evidence),rows=[],intervals=[];
 const unidentified=loans.filter(r=>!logical(r,['loan'])).map(r=>({type:'loan',id:r.id??null}));const scope=r=>r.library===library&&r.copy===copy&&r.revision===revision;
 for(const [loan,ls] of lg){const l=ls[0];let reason=null,state=null,start=null,end=null;try{recordType(l,'loan');if(ls.length!==1||li.has(alias(l.id))||le.has(alias(l.evidence)))throw Error('duplicate/conflicting loan');if(!scope(l))throw Error('wrong loan scope');state=one(l.state,['active','returned'],'loan state');start=day(l.checkout);if(start>cutoff)throw Error('checkout after cutoff');if(state==='active'){if(l.returnDate!=null)throw Error('active loan has return date');end=cutoff+1}else{end=day(l.returnDate);if(end>cutoff)throw Error('return after cutoff');if(end<start)throw Error('reversed return interval')}
 intervals.push({index:rows.length,start,end})
 }catch(err){reason=err.message}rows.push({loan,state,checkout:start===null?null:fmt(start),endExclusive:end===null?null:fmt(end),status:reason?'held':'recorded',reason})}
 // Also compare supplied coherent spans on duplicate or admin-invalid records conservatively.
 for(const [i,[loan,ls]] of [...lg].entries())if(rows[i].status==='held')for(const l of ls){try{if(!scope(l)||!['active','returned'].includes(l.state))continue;const a=day(l.checkout),b=l.state==='active'&&l.returnDate==null?cutoff+1:l.state==='returned'?day(l.returnDate):null;if(b!==null&&a<=cutoff&&b>=a&&b<=cutoff+1)intervals.push({index:i,start:a,end:b})}catch{}}
 const conflicted=new Set;for(let i=0;i<intervals.length;i++)for(let j=i+1;j<intervals.length;j++){const a=intervals[i],b=intervals[j];if(a.index!==b.index&&a.start<a.end&&b.start<b.end&&a.start<b.end&&b.start<a.end){conflicted.add(a.index);conflicted.add(b.index)}}for(const i of conflicted){rows[i].status='held';rows[i].reason='overlapping copy custody'}
 const recorded=rows.filter(r=>r.status==='recorded').length;
 return {library,copy,revision,cutoff:fmt(cutoff),required:rows.length,recorded,coveragePct:pct(recorded,rows.length),rows,unidentified,extras:[],unclassifiedHeld:unidentified.length,status:!rows.length||heldCount(rows)||unidentified.length?'held':'complete'};
}
