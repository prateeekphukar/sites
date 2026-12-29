import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,one,minutes,bool,claimRecord,int,alias} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'minute');const ids=new Set,ev=new Set,phases=exactArray(x.phases,4,'phases');distinctAlias(phases,'phase');
 const rows=phases.map(r=>{receipt(r,x,ids,ev);matchUnit(r,x);return {phase:one(r.phase,['A','G','F','C'],'phase'),duration:minutes(r.duration,'duration')}});
 const d=k=>rows.find(r=>r.phase===k).duration,A=d('A'),G=d('G'),F=d('F'),C=d('C'),s=minutes(x.s,'start'),rel=claimRecord(x.release,x,ids,ev);if(rel.phase!=='G'||bool(rel.released,'released')!==true)throw Error('gap release not explicitly evidenced');
 const gapStart=s+A,gapEnd=gapStart+G,end=gapEnd+F+C,station=A+G+F+C,staff=A+F+C,released=G,actual={gapStart,gapEnd,end,station,staff,released},c=claimRecord(x.claims,x,ids,ev),claims={};for(const k of Object.keys(actual))claims[k]=int(c[k],0,500000,'claimed '+k);const mismatches=Object.keys(actual).filter(k=>actual[k]!==claims[k]);
 return {status:mismatches.length?'held':'complete',actual,claims,mismatches}
})}
