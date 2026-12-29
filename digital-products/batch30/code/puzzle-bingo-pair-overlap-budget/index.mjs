import {hold,exactArray,letters,int,receipt} from '../common.mjs';
export function run(x){return hold(x,()=>{
 const ids=new Set,evidence=new Set,cap=int(x.cap,0,8,'overlap cap');
 const card=r=>{receipt(r,x,ids,evidence);if(r.center!=='FREE')throw Error('center must be FREE');const values=exactArray(r.tokens,8,'tokens').map(v=>letters(v,1,16,'token'));if(values.includes('FREE'))throw Error('FREE forbidden outside center');if(new Set(values).size!==8)throw Error('duplicate card token');return values};
 const a=card(x.cardA),b=card(x.cardB),shared=a.filter(t=>b.includes(t)).sort(),overlap=shared.length;
 return {status:overlap<=cap?'complete':'held',overlap,cap,excess:Math.max(0,overlap-cap),shared,unionCount:16-overlap}
})}
