import {hold,expectUnit,int,multiple4,ceilDiv} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'page');const P=int(x.P,1,1000000,'P'),S=multiple4(x.S,'S'),q=Math.floor(P/S),r=P%S,sig=q+(r>0?1:0),minimal=q*S+(r?ceilDiv(r,4)*4:0),fixed=sig*S,actual={q,r,sig,minimal,minimalBlank:minimal-P,minimalSheets:minimal/4,fixed,fixedBlank:fixed-P,fixedSheets:fixed/4},claims={};for(const k of Object.keys(actual))claims[k]=int(x.claims?.[k],0,1000064,'claimed '+k);const mismatches=Object.keys(actual).filter(k=>actual[k]!==claims[k]);
 return {status:mismatches.length?'held':'complete',actual,claims,mismatches}
})}
