import {inventory,int,alias,one,bool,blank,ratio} from '../common.mjs';
export function run(x){
 const a=inventory(x,'repeat',r=>{const course=alias(r.course),credits=int(r.credits,0,100,'credits'),state=one(r.state,['COMPLETED','WITHDRAWN'],'state'),includeQuality=bool(r.includeQuality,'includeQuality'),earnedCredit=bool(r.earnedCredit,'earnedCredit');
 for(const k of ['qualityEvidence','creditEvidence']){alias(r[k],k);if(r[k]===x.policyEvidence||x.records.some(q=>q.evidence===r[k])||x.records.reduce((n,q)=>n+(q.qualityEvidence===r[k]?1:0)+(q.creditEvidence===r[k]?1:0),0)!==1)throw Error('duplicate decision receipt')}
 if(state==='WITHDRAWN'&&(includeQuality||earnedCredit))throw Error('withdrawn cannot be included or earned');
 let quality=null;if(includeQuality)quality=int(r.quality,0,10000,'quality');else if(!blank(r.quality)){if(state==='WITHDRAWN')throw Error('withdrawn quality must be blank');quality=int(r.quality,0,10000,'quality')}
 return {course,credits,state,includeQuality,earnedCredit,quality}});
 const cap=int(x.creditCap,0,100000,'credit cap');let totals=null,reason=null;if(a.eligible){if(new Set(a.rows.map(r=>r.course)).size!==a.rows.length)reason='duplicate course alias';else{let attempted=0,n=0,d=0,claimed=0;for(const r of a.rows){attempted+=r.credits;if(r.includeQuality){n+=r.credits*r.quality;d+=r.credits}if(r.earnedCredit)claimed+=r.credits}const excess=Math.max(0,claimed-cap);totals={attempted,qualityNumerator:n,qualityDenominator:d,qualityRatio:d?{numerator:n,denominator:d}:null,claimed,cap,excess,verifiedEarned:excess?null:claimed};if(excess)reason='earned credit claims exceed cap'}}
 return {...a,totals,reason,status:a.eligible&&!reason?'complete':'held'}
}
