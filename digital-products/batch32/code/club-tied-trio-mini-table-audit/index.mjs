import {hold,roster,exactArray,game,receipt,member,score,pairKey,expectedPairs,int,one} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const a=roster(x.roster,3),ids=new Set,ev=new Set;one(x.rule,['3/1/0'],'fictional rule');
 const claims=exactArray(x.claims,3,'claims').map(r=>{receipt(r,x,ids,ev);return {team:member(r.team,a),overall:score(r.overall,'overall'),points:score(r.points,'claimed points'),diff:int(r.diff,-20000,20000,'claimed diff')}});if(new Set(claims.map(r=>r.team)).size!==3)throw Error('duplicate claimed team');if(new Set(claims.map(r=>r.overall)).size!==1)throw Error('overall points not tied');
 const games=exactArray(x.games,3,'games').map(r=>game(r,x,a,ids,ev)),keys=games.map(g=>pairKey(g.home,g.away));if(new Set(keys).size!==3||!expectedPairs(a).every(([p,q])=>keys.includes(pairKey(p,q))))throw Error('missing or duplicate pair');
 const rows=a.map(team=>{let points=0,forScore=0,against=0;for(const g of games){if(g.home!==team&&g.away!==team)continue;const f=g.home===team?g.homeScore:g.awayScore,b=g.home===team?g.awayScore:g.homeScore;forScore+=f;against+=b;points+=f>b?3:f===b?1:0}const diff=forScore-against,c=claims.find(r=>r.team===team);return {team,points,forScore,against,diff,claimedPoints:c.points,claimedDiff:c.diff,matches:points===c.points&&diff===c.diff}});
 return {status:rows.every(r=>r.matches)?'complete':'held',pairCount:keys.length,rows}
})}
