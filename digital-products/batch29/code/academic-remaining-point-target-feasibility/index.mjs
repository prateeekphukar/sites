import {inventory,points,int,ratio} from '../common.mjs';
export function run(x){
 const a=inventory(x,'scenario',r=>{const possible=points(r.possible,'possible'),earned=int(r.earned,0,possible,'earned'),remaining=points(r.remaining,'remaining'),target=int(r.target,0,10000,'target bps');if(possible+remaining===0)throw Error('zero final denominator');return {possible,earned,remaining,target}});
 const outcomes=a.eligible?a.rows.map(r=>{const d=r.possible+r.remaining,threshold=Math.ceil(r.target*d/10000),needed=Math.max(0,threshold-r.earned);return {item:r.item,threshold,needed,min:ratio(r.earned,d),max:ratio(r.earned+r.remaining,d),outcome:needed===0?'already-safe':needed<=r.remaining?'feasible':'impossible',noRemaining:r.remaining===0}}):null;
 return {...a,outcomes,status:a.eligible?'complete':'held'}
}
