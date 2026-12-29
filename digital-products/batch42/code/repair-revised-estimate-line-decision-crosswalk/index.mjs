import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,alias,one} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'record');const ids=new Set,ev=new Set,p=exactArray(x.prior,3,'prior'),c=exactArray(x.current,3,'current');distinctAlias(p,'line');distinctAlias(c,'line');
 const prior=p.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {line:r.line,fingerprint:alias(r.fingerprint,'fingerprint'),decision:one(r.decision,['ACCEPTED','NOT_ACCEPTED','PENDING'],'prior decision')}});
 const rows=c.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const fingerprint=alias(r.fingerprint,'fingerprint'),old=prior.find(v=>v.line===r.line),classification=!old?'unmatched':old.fingerprint!==fingerprint?'changed fingerprint':old.decision!=='ACCEPTED'?'nonaccepted':'unchanged prior accepted';return {line:r.line,fingerprint,priorFingerprint:old?.fingerprint??null,priorDecision:old?.decision??null,classification}});
 const counts={unchangedPriorAccepted:rows.filter(r=>r.classification==='unchanged prior accepted').length,changed:rows.filter(r=>r.classification==='changed fingerprint').length,unmatched:rows.filter(r=>r.classification==='unmatched').length,nonaccepted:rows.filter(r=>r.classification==='nonaccepted').length},unusedPrior=prior.filter(r=>!rows.some(v=>v.line===r.line)).map(r=>r.line);
 return {status:counts.unchangedPriorAccepted===3?'complete':'held',rows,counts,unusedPrior,currentApproval:'not inferred'}
})}
