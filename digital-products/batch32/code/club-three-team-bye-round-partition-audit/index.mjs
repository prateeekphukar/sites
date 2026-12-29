import {hold,roster,exactArray,pair,receipt,member,pairKey,expectedPairs} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const a=roster(x.roster,3),ids=new Set,ev=new Set,roundIds=new Set;
 const rounds=exactArray(x.rounds,3,'rounds').map(r=>{receipt(r,x,ids,ev);if(roundIds.has(r.round))throw Error('duplicate round');if(!Number.isInteger(r.round)||r.round<1||r.round>3)throw Error('invalid round');roundIds.add(r.round);
 const played=pair(r.played,'played').map(v=>member(v,a)),bye=member(r.bye,a);if(played[0]===played[1])throw Error('self pairing');return {round:r.round,played,bye,partition:new Set([...played,bye]).size===3}});
 const pairs=expectedPairs(a).map(p=>({pair:p,count:rounds.filter(r=>pairKey(...r.played)===pairKey(...p)).length})),byes=a.map(team=>({team,count:rounds.filter(r=>r.bye===team).length})),pairCoverage=pairs.every(p=>p.count===1),byeCoverage=byes.every(b=>b.count===1),partitions=rounds.every(r=>r.partition);
 return {status:partitions&&pairCoverage&&byeCoverage?'complete':'held',rounds,pairs,byes,pairCoverage,byeCoverage,partitions}
})}
