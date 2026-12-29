import {hold,exactArray,receipt,alias,nonneg,positive,int} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const unit=x.unit;if(unit!=='mm')throw Error('unit must be mm');const compatibility=alias(x.compatibility,'compatibility'),length=positive(x.length,'continuous length'),bundle=int(x.bundle,1,6,'bundle size'),request=nonneg(x.request,'request'),ids=new Set,evidence=new Set,seen=new Set;
 const rows=exactArray(x.remnants,3,'remnants').map(r=>{receipt(r,x,ids,evidence);const remnant=alias(r.remnant,'remnant');if(seen.has(remnant))throw Error('duplicate remnant alias');seen.add(remnant);if(r.compatibility!==compatibility||r.unit!==unit)throw Error('incompatible remnant or unit');const mm=nonneg(r.mm,'remnant mm'),segments=Math.floor(mm/length),leftover=mm-segments*length;return {remnant,mm,segments,leftover}});
 const totalMm=rows.reduce((n,r)=>n+r.mm,0),segments=rows.reduce((n,r)=>n+r.segments,0),bundles=Math.floor(segments/bundle),pooledBundles=Math.floor(totalMm/(length*bundle));
 return {status:bundles>=request?'complete':'held',rows,totalMm,segments,bundles,pooledBundles,request,shortfall:Math.max(0,request-bundles),looseSegments:segments%bundle}
})}
