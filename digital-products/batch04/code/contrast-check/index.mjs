import {object,str} from '../common.mjs';
function color(s,label){
  str(s,label,7);
  if(!/^#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?$/.test(s)) throw new Error(label+' must be opaque #RGB or #RRGGBB');
  const h=s.slice(1), hex=h.length===3?[...h].map(x=>x+x).join(''):h;
  return [0,2,4].map(i=>parseInt(hex.slice(i,i+2),16));
}
function luminance(rgb){
  const c=rgb.map(v=>{const x=v/255;return x<=0.04045?x/12.92:((x+0.055)/1.055)**2.4});
  return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2];
}
export function run(input){
  const {foreground,background}=object(input);
  const f=luminance(color(foreground,'foreground')),b=luminance(color(background,'background'));
  const ratio=(Math.max(f,b)+0.05)/(Math.min(f,b)+0.05);
  return {foreground,background,ratio,ratioDisplay:ratio.toFixed(5)+':1',thresholds:{AA_regularText:ratio>=4.5,AA_largeText:ratio>=3,AAA_regularText:ratio>=7,AAA_largeText:ratio>=4.5},scope:'Opaque solid sRGB colors only; threshold check is not an accessibility certification.'};
}
