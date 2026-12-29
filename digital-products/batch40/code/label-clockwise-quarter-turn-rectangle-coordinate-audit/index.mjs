import {hold,expectUnit,matchUnit,receipt,alias,dim,int,one} from '../common.mjs';
export function run(x){return hold(x,()=>{
 expectUnit(x,'mm');one(x.turn,['CW90'],'turn');one(x.frame,['TOP_LEFT_X_RIGHT_Y_DOWN'],'frame');const ids=new Set,ev=new Set,s=x.source,o=x.observed;receipt(s,x,ids,ev);receipt(o,x,ids,ev);matchUnit(s,x);matchUnit(o,x);const source=alias(s.record,'source alias'),observed=alias(o.record,'observed alias');if(source===observed)throw Error('duplicate source/observed alias');
 const W=dim(s.W,'W'),H=dim(s.H,'H'),sx=int(s.x,0,W-1,'x'),sy=int(s.y,0,H-1,'y'),w=int(s.w,1,W-sx,'w'),h=int(s.h,1,H-sy,'h'),actual={W:H,H:W,x:H-(sy+h),y:sx,w:h,h:w};
 const claims={W:dim(o.W,'claimed W'),H:dim(o.H,'claimed H'),x:int(o.x,0,10000,'claimed x'),y:int(o.y,0,10000,'claimed y'),w:dim(o.w,'claimed w'),h:dim(o.h,'claimed h')};if(claims.x+claims.w>claims.W||claims.y+claims.h>claims.H)throw Error('observed rectangle outside frame');const matches=Object.keys(actual).every(k=>actual[k]===claims[k]);
 return {status:matches?'complete':'held',source,observed,actual,claims,matches}
})}
