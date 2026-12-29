import {hold,expectUnit,matchUnit,pair,receipt,distinctAlias,nonneg} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'count');const opening=nonneg(x.opening,'opening'),ids=new Set,ev=new Set,input=pair(x.tickets,'tickets');distinctAlias(input,'ticket');
 const rows=input.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);const reserve=nonneg(r.reserve,'reserve'),issue=nonneg(r.issue,'issue'),release=nonneg(r.release,'release');if(issue+release>reserve)throw Error('issue plus release exceeds ticket reservation');return {ticket:r.ticket,reserve,issue,release,held:reserve-issue-release}});
 const reserves=rows.reduce((n,r)=>n+r.reserve,0);if(reserves>opening)throw Error('reservation sum exceeds opening');const issues=rows.reduce((n,r)=>n+r.issue,0),releases=rows.reduce((n,r)=>n+r.release,0),onhand=opening-issues,held=rows.reduce((n,r)=>n+r.held,0),unreserved=onhand-held;
 return {status:'complete',rows,opening,reserves,issues,releases,onhand,held,unreserved}
})}
