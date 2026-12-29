import {hold,expectUnit,matchUnit,exactArray,receipt,distinctAlias,int,one} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'page');let p=int(x.p,1,1000000,'p');const initial=p,ids=new Set,ev=new Set,input=exactArray(x.sections,3,'sections');distinctAlias(input,'section');
 const rows=input.map((r,i)=>{receipt(r,x,ids,ev);matchUnit(r,x);if(r.position!==i+1)throw Error('sections must be ordered 1..3');const length=int(r.length,1,100000,'length'),target=one(r.target,['ODD','EVEN'],'target'),blank=p%2===(target==='ODD'?1:0)?0:1,start=p+blank,end=start+length-1;p=end+1;const claimedStart=int(r.claimedStart,1,1300004,'claimed start'),claimedEnd=int(r.claimedEnd,1,1300004,'claimed end'),claimedBlank=int(r.claimedBlank,0,1,'claimed blank');return {section:r.section,length,target,start,end,blank,claimedStart,claimedEnd,claimedBlank,matches:start===claimedStart&&end===claimedEnd&&blank===claimedBlank}});
 const totalBlank=rows.reduce((n,r)=>n+r.blank,0),next=p,claimedTotal=int(x.claimedTotal,0,3,'claimed total blank'),claimedNext=int(x.claimedNext,1,1300004,'claimed next'),matches=rows.every(r=>r.matches)&&totalBlank===claimedTotal&&next===claimedNext;
 return {status:matches?'complete':'held',initial,rows,totalBlank,next,claimedTotal,claimedNext,matches}
})}
