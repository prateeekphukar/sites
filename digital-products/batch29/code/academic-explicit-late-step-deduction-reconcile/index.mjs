import {inventory,score,points,int,maximum,alias} from '../common.mjs';
export function run(x){
 const a=inventory(x,'submission',r=>{const {earned,max}=score(r),due=points(r.due,'due'),submitted=points(r.submitted,'submitted'),grace=points(r.grace,'grace'),step=maximum(r.step),perStep=points(r.perStep,'perStep'),floor=int(r.floor,0,max,'floor'),reported=int(r.reported,0,max,'reported');
 alias(r.reportEvidence,'report evidence');if(r.reportScope!==x.scope||r.reportVersion!==x.version)throw Error('wrong report scope/version');if(r.reportEvidence===x.policyEvidence||x.records.some(q=>q.evidence===r.reportEvidence)||x.records.filter(q=>q.reportEvidence===r.reportEvidence).length!==1)throw Error('reused report evidence');
 const delay=Math.max(0,submitted-due-grace),steps=Math.ceil(delay/step),nominal=steps*perStep,adjusted=Math.min(earned,Math.max(floor,earned-nominal)),actual=earned-adjusted;
 return {earned,max,due,submitted,grace,step,perStep,floor,reported,delay,steps,nominal,adjusted,actual,matches:reported===adjusted}});
 const matched=a.rows.filter(r=>r.matches===true).length;
 return {...a,matched,status:a.eligible&&matched===a.required?'complete':'held'}
}
