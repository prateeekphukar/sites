import {hold,roster,exactArray,pair,receipt,member,pairKey,expectedPairs} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const a=roster(x.roster,4),ids=new Set,ev=new Set,roundIds=new Set;
 const rounds=exactArray(x.rounds,3,'rounds').map(r=>{receipt(r,x,ids,ev);if(!Number.isInteger(r.round)||r.round<1||r.round>3)throw Error('invalid round');if(roundIds.has(r.round))throw Error('duplicate round');roundIds.add(r.round);
 const pairs=pair(r.pairs,'pairs').map(p=>pair(p,'partner pair').map(v=>member(v,a)));if(pairs.some(p=>p[0]===p[1]))throw Error('self partner');return {round:r.round,pairs,partition:new Set(pairs.flat()).size===4}});
 const pCounts=new Map,oCounts=new Map,add=(m,p,q)=>{const k=pairKey(p,q);m.set(k,(m.get(k)||0)+1)};
 for(const r of rounds){if(!r.partition)continue;const [p,q]=r.pairs;add(pCounts,...p);add(pCounts,...q);for(const z of p)for(const w of q)add(oCounts,z,w)}
 const pairs=expectedPairs(a).map(p=>({pair:p,partners:pCounts.get(pairKey(...p))||0,opponents:oCounts.get(pairKey(...p))||0})),partitions=rounds.every(r=>r.partition),missingPartners=pairs.filter(p=>p.partners===0).length,repeatedPartners=pairs.filter(p=>p.partners>1).length,opponentMismatches=pairs.filter(p=>p.opponents!==2).length;
 return {status:partitions&&missingPartners===0&&repeatedPartners===0&&opponentMismatches===0?'complete':'held',rounds,pairs,partitions,missingPartners,repeatedPartners,opponentMismatches}
})}
