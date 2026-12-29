import {hold,roster,pair,game,receipt,member,pairKey} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const a=roster(x.roster,4),ids=new Set,ev=new Set,games=pair(x.semis,'semis').map(r=>game(r,x,a,ids,ev));
 for(let i=0;i<2;i++)if(pairKey(games[i].home,games[i].away)!==pairKey(a[2*i],a[2*i+1]))throw Error('wrong semifinal seed pair');
 receipt(x.final,x,ids,ev);const slots=pair(x.final.slots,'final slots').map(v=>member(v,a));if(new Set(slots).size!==2)throw Error('duplicate final participant');
 const rows=games.map((g,i)=>{const winner=g.homeScore===g.awayScore?null:g.homeScore>g.awayScore?g.home:g.away;return {slot:i+1,winner,claimed:slots[i],matches:winner!==null&&winner===slots[i]}});
 return {status:rows.every(r=>r.matches)?'complete':'held',rows,unresolvedTies:rows.filter(r=>r.winner===null).length}
})}
