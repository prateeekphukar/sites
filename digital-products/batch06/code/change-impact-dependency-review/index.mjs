import {object,id,arr,uniqueMap} from '../common.mjs';
export function run(input){
 const {nodes,edges,changed}=object(input);
 const ids=arr(nodes,'nodes',1,500).map(x=>id(x,'node ID'));
 if(new Set(ids).size!==ids.length)throw new Error('duplicate node ID');
 const adj=new Map(ids.map(x=>[x,[]])),incoming=new Map(ids.map(x=>[x,0])),pairs=new Set();
 for(const raw of arr(edges,'edges',0,5000)){
   const e=object(raw,'edge'),from=id(e.from,'from'),to=id(e.to,'to');
   if(!adj.has(from)||!adj.has(to))throw new Error('edge endpoint is unknown');
   const k=JSON.stringify([from,to]);if(pairs.has(k))throw new Error('duplicate edge');pairs.add(k);
   adj.get(from).push(to);incoming.set(to,incoming.get(to)+1);
 }
 const seeds=arr(changed,'changed',1,500).map(x=>id(x,'changed node'));
 if(new Set(seeds).size!==seeds.length||seeds.some(x=>!adj.has(x)))throw new Error('changed nodes must be unique, known IDs');
 const dist=new Map(seeds.map(x=>[x,0])),q=[...seeds];
 for(let i=0;i<q.length;i++)for(const next of adj.get(q[i]))if(!dist.has(next)){dist.set(next,dist.get(q[i])+1);q.push(next)}
 const topoQueue=ids.filter(x=>!incoming.get(x)),topo=[];
 for(let i=0;i<topoQueue.length;i++){
   const n=topoQueue[i];topo.push(n);
   for(const y of adj.get(n)){incoming.set(y,incoming.get(y)-1);if(!incoming.get(y))topoQueue.push(y)}
 }
 let witness=null;
 if(topo.length!==ids.length){
   const state=new Map(),stack=[];
   function visit(n){
     state.set(n,1);stack.push(n);
     for(const y of adj.get(n)){
       if(state.get(y)===1){witness=stack.slice(stack.indexOf(y)).concat(y);return true}
       if(!state.has(y)&&visit(y))return true;
     }
     stack.pop();state.set(n,2);return false;
   }
   for(const n of ids)if(!state.has(n)&&visit(n))break;
 }
 return {cycleDetected:witness!==null,cycleWitness:witness,changedNodes:seeds,impactedNodes:q.filter(n=>dist.get(n)>0).map(id=>({id,minimumDependencyHops:dist.get(id),impact:dist.get(id)===1?'direct':'transitive'})),affectedNodeCount:q.length,graphOrderForReview:witness?null:topo,unaffectedNodes:ids.filter(x=>!dist.has(x)),note:'Edges point from prerequisite to dependent. Reachability and graph-cycle checks only; graph order is an informational topological order, not a deployment or migration instruction.'}
}
