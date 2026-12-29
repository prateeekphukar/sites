import {inventory,maximum,int,one,blank,ratio} from '../common.mjs';
export function run(x){
 const a=inventory(x,'assessment',r=>{const max=maximum(r.max),state=one(r.state,['GRADED','MISSING_ZERO','EXCUSED','NOT_GRADED'],'state');let earned=null;if(state==='GRADED'||state==='MISSING_ZERO')earned=int(r.earned,0,state==='MISSING_ZERO'?0:max,'earned');else if(!blank(r.earned))throw Error('excluded or pending score must be blank');return {max,state,earned}});
 let totals=null;if(a.eligible){let n=0,d=0,p=0,e=0;for(const r of a.rows){if(r.state==='GRADED'||r.state==='MISSING_ZERO'){n+=r.earned;d+=r.max}else if(r.state==='NOT_GRADED')p+=r.max;else e+=r.max}totals={currentEarned:n,currentPossible:d,pendingPossible:p,excludedPossible:e,current:ratio(n,d),finalMin:ratio(n,d+p),finalMax:ratio(n+p,d+p)}}
 return {...a,totals,status:a.eligible?'complete':'held'}
}
