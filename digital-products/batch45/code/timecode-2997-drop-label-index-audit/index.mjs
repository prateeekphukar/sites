import {hold,expectUnit,matchUnit,receipt,int,claimRecord} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'frame');const ids=new Set,ev=new Set,l=x.label;receipt(l,x,ids,ev);matchUnit(l,x);if(l.N!==30000||l.D!==1001||l.mode!=='DF')throw Error('explicit 30000/1001 DF required');const h=int(l.h,0,23,'HH'),m=int(l.m,0,59,'MM'),s=int(l.s,0,59,'SS'),f=int(l.f,0,29,'FF');if(s===0&&m%10!==0&&f<2)throw Error('invalid dropped label');
 const T=60*h+m,nominal=(3600*h+60*m+s)*30+f,dropped=2*(T-Math.floor(T/10)),index=nominal-dropped,actual={nominal,dropped,index},c=claimRecord(x.claims,x,ids,ev),claims={};for(const k of Object.keys(actual))claims[k]=int(c[k],0,2591999,'claimed '+k);const mismatches=Object.keys(actual).filter(k=>actual[k]!==claims[k]);return {status:mismatches.length?'held':'complete',actual,claims,mismatches}
})}
