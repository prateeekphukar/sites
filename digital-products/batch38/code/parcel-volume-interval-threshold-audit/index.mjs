import {hold,expectUnit,axes,int,one} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const lower=axes(x.lower,'lower'),upper=axes(x.upper,'upper');if(lower.some((n,i)=>n>upper[i]))throw Error('axis lower exceeds upper');
 const product=a=>a.reduce((n,v)=>n*v,1),min=product(lower),max=product(upper),threshold=int(x.threshold,1,1000000000000,'threshold'),classification=max<threshold?'BELOW':min>=threshold?'AT_OR_ABOVE':'STRADDLES',claimedMin=int(x.claimedMin,1,1000000000000,'claimed min'),claimedMax=int(x.claimedMax,1,1000000000000,'claimed max'),claimedClass=one(x.claimedClass,['BELOW','AT_OR_ABOVE','STRADDLES'],'claimed class'),matches=min===claimedMin&&max===claimedMax&&classification===claimedClass;
 return {status:matches?'complete':'held',lower,upper,min,max,threshold,classification,claimedMin,claimedMax,claimedClass,matches}
})}
