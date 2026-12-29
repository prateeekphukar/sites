import {object,row,arr,id,amount,optText,groups,duplicateSet} from '../common.mjs';
function fixed(x,k,signed=false){if(x===null||x===undefined)return null;if(typeof x!=='number'||!Number.isFinite(x)||Math.abs(x)>1e9||(!signed&&x<0)||Number(x.toFixed(6))!==x)throw Error(k+' must be a finite '+(signed?'signed':'nonnegative')+' decimal ≤1e9 magnitude, max six decimals');return Math.round(x*1e6)}
const signed=(x,k)=>fixed(x,k,true);
const display=x=>x===null?null:x/1e6
function box(x,k){if(x===null||x===undefined)return null;object(x,k);return {left:signed(x.left,k+' left'),right:signed(x.right,k+' right'),top:signed(x.top,k+' top'),bottom:signed(x.bottom,k+' bottom')}}
const sides=['left','right','top','bottom'];
function margins(x){if(x===null||x===undefined)return null;object(x,'minimum bleed');return Object.fromEntries(sides.map(s=>[s,fixed(x[s],s+' minimum bleed')]))}
const completeBox=b=>b&&sides.every(s=>b[s]!==null)&&b.right>b.left&&b.bottom>b.top;
export function run(input){
 object(input);
 const req=arr(input.requirements,'requirements').map(x=>{row(x);return {pageId:id(x.pageId),version:id(x.version),unit:optText(x.unit,'unit'),width:fixed(x.width,'required width'),height:fixed(x.height,'required height'),minimumBleed:margins(x.minimumBleed),tolerance:fixed(x.tolerance,'trim tolerance'),reference:optText(x.reference,'requirement reference')}});
 const obs=arr(input.observations,'observations').map(x=>{row(x);return {recordId:id(x.recordId),pageId:id(x.pageId),version:id(x.version),unit:optText(x.unit,'observed unit'),trim:box(x.trim,'trim box'),bleed:box(x.bleed,'bleed box'),reference:optText(x.reference,'metadata reference')}});
 const qm=groups(req,x=>x.pageId),om=groups(obs,x=>x.pageId),dup=duplicateSet(obs,x=>x.recordId),refs=duplicateSet(obs.filter(x=>x.reference),x=>x.reference);
 const rows=[...qm].map(([pageId,qs])=>{
  const q=qs[0],os=om.get(pageId)||[],o=os[0],r=[];
  if(qs.length!==1||!q.reference||!q.width||!q.height||q.tolerance===null||!q.unit||!q.minimumBleed||sides.some(s=>q.minimumBleed[s]===null))r.push('page-requirement-not-evidenced');
  if(os.length!==1)r.push(os.length?'ambiguous-box-record':'missing-box-record');
  if(os.some(x=>dup.has(x.recordId)))r.push('duplicate-observation-id');
  if(os.some(x=>x.reference&&refs.has(x.reference)))r.push('duplicate-box-reference');
  if(o){if(o.version!==q.version||o.unit!==q.unit)r.push('page-version-or-unit-mismatch');
   if(!o.reference||!completeBox(o.trim)||!completeBox(o.bleed))r.push('boxes-not-evidenced-or-invalid');}
  let width=null,height=null,m=null,d=null,contained=null;
  if(!r.length){
   const t=o.trim,b=o.bleed;width=t.right-t.left;height=t.bottom-t.top;
   m={left:t.left-b.left,right:b.right-t.right,top:t.top-b.top,bottom:b.bottom-t.bottom};
   // Exact integer arithmetic in millionths of the declared unit.
   d=Object.fromEntries(sides.map(s=>[s,Math.max(0,q.minimumBleed[s]-m[s])]));
   contained=t.left>=b.left&&t.right<=b.right&&t.top>=b.top&&t.bottom<=b.bottom;
   if(!contained)r.push('trim-not-contained-in-bleed');
   if(Math.abs(width-q.width)>q.tolerance||Math.abs(height-q.height)>q.tolerance)r.push('trim-size-outside-tolerance');
   if(sides.some(s=>d[s]>0))r.push('bleed-minimum-deficit');
  }
  return {pageId,version:q.version,unit:q.unit,status:r.length?'hold':'box-requirements-matched',observedTrimWidth:display(width),observedTrimHeight:display(height),contained,observedBleed:m&&Object.fromEntries(sides.map(s=>[s,display(m[s])])),bleedDeficits:d&&Object.fromEntries(sides.map(s=>[s,display(d[s])])),reasons:r};
 });
 return {rows,unmatchedObservationIds:obs.filter(x=>!qm.has(x.pageId)).map(x=>x.recordId),notice:'Arithmetic review of supplied signed page-box metadata with x rightward and y downward only; no file transformation, printer or compliance guarantee.'};
}
