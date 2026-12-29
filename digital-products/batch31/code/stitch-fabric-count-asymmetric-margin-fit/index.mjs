import {hold,int,one,ceilDiv} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const w=int(x.stitchW,1,1000,'stitchW'),h=int(x.stitchH,1,1000,'stitchH'),count=int(x.count,1,100,'count'),over=one(x.over,[1,2],'over'),den=count*10;
 const l=int(x.left,0,1000,'left'),r=int(x.right,0,1000,'right'),t=int(x.top,0,1000,'top'),b=int(x.bottom,0,1000,'bottom'),pw=int(x.pieceW,1,10000,'pieceW'),ph=int(x.pieceH,1,10000,'pieceH');
 const nw=w*over*254,nh=h*over*254,bw=ceilDiv(nw,den),bh=ceilDiv(nh,den),rw=bw+l+r,rh=bh+t+b,dx=pw-rw,dy=ph-rh;
 return {status:dx>=0&&dy>=0?'complete':'held',width:{numerator:nw,denominator:den,baseCeil:bw,margins:l+r,required:rw,piece:pw,delta:dx,deficit:Math.max(0,-dx)},height:{numerator:nh,denominator:den,baseCeil:bh,margins:t+b,required:rh,piece:ph,delta:dy,deficit:Math.max(0,-dy)}}
})}
