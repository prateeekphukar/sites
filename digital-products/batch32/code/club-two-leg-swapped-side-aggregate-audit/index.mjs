import {hold,roster,pair,game,receipt,member,score,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const a=roster(x.roster,2),ids=new Set,ev=new Set,games=pair(x.games,'games').map(r=>game(r,x,a,ids,ev)),[g,h]=games;if(g.home!==h.away||g.away!==h.home)throw Error('home and away roles not swapped');
 const claims=pair(x.claims,'claims').map(r=>{receipt(r,x,ids,ev);return {team:member(r.team,a),total:int(r.total,0,20000,'claimed total')}});if(new Set(claims.map(r=>r.team)).size!==2)throw Error('duplicate claimed team');
 const rows=a.map(team=>{const total=games.reduce((n,g)=>n+(g.home===team?g.homeScore:g.awayScore),0),claimed=claims.find(r=>r.team===team).total;return {team,total,claimed,matches:total===claimed}});
 const higher=rows[0].total===rows[1].total?null:rows[0].total>rows[1].total?rows[0].team:rows[1].team;
 return {status:rows.every(r=>r.matches)?'complete':'held',rows,homeRaw:g.homeScore+h.homeScore,awayRaw:g.awayScore+h.awayScore,higher,tied:higher===null}
})}
