import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,int,multiple4,one} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'page');const L=int(x.L,1,1000000,'L'),N=multiple4(x.N,'N'),k=int(x.k,1,N/4,'k'),direction=one(x.direction,['LTR','RTL'],'direction'),FL=L+N-1-2*(k-1),FR=L+2*(k-1),BL=FR+1,BR=FL-1,expected=direction==='LTR'?{FL,FR,BL,BR}:{FL:FR,FR:FL,BL:BR,BR:BL},ids=new Set,ev=new Set,input=exactArray(x.positions,4,'positions');distinctAlias(input,'position');
 const claims={};for(const r of input){receipt(r,x,ids,ev);matchUnit(r,x);one(r.position,['FL','FR','BL','BR'],'position');claims[r.position]=int(r.page,1,1000064,'observed page')}
 const rows=['FL','FR','BL','BR'].map(position=>({position,expected:expected[position],observed:claims[position],matches:expected[position]===claims[position]})),mismatches=rows.filter(r=>!r.matches).length;
 return {status:mismatches?'held':'complete',direction,rows,mismatches}
})}
