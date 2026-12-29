import {hold,pair,receipt,alias,nonneg,positive,ceilDiv} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const projects=pair(x.projects,'projects').map(v=>alias(v,'project'));if(new Set(projects).size!==2)throw Error('duplicate project alias');
 const ids=new Set,evidence=new Set,colors=new Set;
 const rows=pair(x.colors,'colors').map(r=>{receipt(r,x,ids,evidence);const color=alias(r.color,'color');if(colors.has(color))throw Error('duplicate color alias');colors.add(color);if(r.unit!=='mm')throw Error('unit must be mm');
 const required=pair(r.required,'required').map(v=>({project:alias(v.project,'project'),mm:nonneg(v.mm,'required mm')}));if(new Set(required.map(v=>v.project)).size!==2||!required.every(v=>projects.includes(v.project)))throw Error('required projects mismatch');
 const total=required.reduce((n,v)=>n+v.mm,0),stock=nonneg(r.stock,'stock'),capacity=positive(r.capacity,'capacity'),deficit=Math.max(0,total-stock),packs=ceilDiv(deficit,capacity);return {color,total,stock,capacity,deficit,packs}});
 const totalPacks=rows.reduce((n,r)=>n+r.packs,0),totalDeficit=rows.reduce((n,r)=>n+r.deficit,0),pooledLowerBound=rows[0].capacity===rows[1].capacity?ceilDiv(totalDeficit,rows[0].capacity):null;
 return {status:'complete',rows,totalDeficit,totalPacks,pooledLowerBound}
})}
