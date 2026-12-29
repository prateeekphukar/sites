import {hold,roster,exactArray,member,receipt,score,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const a=roster(x.roster,4),ids=new Set,ev=new Set;
 const data=exactArray(x.claims,4,'claims').map(r=>{receipt(r,x,ids,ev);const team=member(r.team,a),points=score(r.points,'points'),forScore=score(r.forScore,'for'),against=score(r.against,'against'),claimed=int(r.rank,1,4,'claimed rank');return {team,points,forScore,against,diff:forScore-against,claimed}});if(new Set(data.map(r=>r.team)).size!==4)throw Error('duplicate claimed team');
 const higher=(p,q)=>p.points>q.points||p.points===q.points&&(p.diff>q.diff||p.diff===q.diff&&p.forScore>q.forScore);
 const rows=a.map(team=>{const r=data.find(v=>v.team===team),rank=1+data.filter(v=>higher(v,r)).length;return {...r,rank,matches:rank===r.claimed}});
 return {status:rows.every(r=>r.matches)?'complete':'held',rows}
})}
