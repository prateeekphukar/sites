import {hold,expectUnit,matchUnit,receipt,alias,one,int,claimRecord} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'minute');const ids=new Set,ev=new Set;
 const read=(r,role)=>{receipt(r,x,ids,ev);matchUnit(r,x);if(r.role!==role)throw Error('wrong snapshot role');return r},d=read(x.default,'DEFAULT'),p=read(x.provider,'PROVIDER'),a=read(x.appointment,'APPOINTMENT'),h=read(x.historical,'HISTORICAL'),c=read(x.current,'CURRENT');
 const duration=v=>int(v,1,100000,'duration'),base=duration(d.duration),override=r=>{one(r.mode,['PRESENT','NONE'],'override mode');if(r.mode==='NONE'){if(r.duration!=='NONE')throw Error('contradictory absent override');return null}return duration(r.duration)},provider=override(p),appointment=override(a),historical=duration(h.duration),historicalRevision=alias(h.revision,'historical revision'),currentRevision=alias(c.revision,'current revision');if(historicalRevision===currentRevision)throw Error('revision aliases must differ');
 const resolved=appointment??provider??base,source=appointment!==null?'APPOINTMENT':provider!==null?'PROVIDER':'DEFAULT',delta=resolved-historical,actual={resolved,source,historical,delta},claims={resolved:duration(c.claimedResolved),source:one(c.claimedSource,['DEFAULT','PROVIDER','APPOINTMENT'],'claimed source'),historical:duration(c.claimedHistorical),delta:int(c.claimedDelta,-100000,100000,'claimed delta')},mismatches=Object.keys(actual).filter(k=>actual[k]!==claims[k]);
 return {status:mismatches.length?'held':'complete',historicalRevision,currentRevision,actual,claims,mismatches}
})}
