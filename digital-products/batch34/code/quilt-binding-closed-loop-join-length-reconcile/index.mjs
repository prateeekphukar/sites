import {hold,expectUnit,positive,nonneg,int,signed} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');const w=positive(x.width,'width'),h=positive(x.height,'height'),n=int(x.n,1,1000,'strip count'),length=positive(x.length,'length'),loss=nonneg(x.loss,'loss');if(loss>length)throw Error('loss exceeds length');
 const gross=n*length,closedJoins=n,openJoins=n-1,closed=gross-closedJoins*loss,open=gross-openJoins*loss,perimeter=2*(w+h),surplus=closed-perimeter;
 const claimedClosed=int(x.claimedClosed,0,1000000000,'claimed closed'),claimedOpen=int(x.claimedOpen,0,1000000000,'claimed open'),claimedPerimeter=int(x.claimedPerimeter,1,4000000,'claimed perimeter'),claimMatches=claimedClosed===closed&&claimedOpen===open&&claimedPerimeter===perimeter;
 return {status:claimMatches&&surplus>=0?'complete':'held',gross,closedJoins,openJoins,closed,open,perimeter,surplus,claimedClosed,claimedOpen,claimedPerimeter,claimMatches}
})}
