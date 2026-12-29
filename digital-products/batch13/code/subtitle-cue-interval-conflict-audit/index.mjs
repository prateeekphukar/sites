import {object,row,arr,id,nullableInt,optText,groups,duplicateSet} from '../common.mjs';
export function run(input){
 object(input);
 const tracks=arr(input.tracks,'tracks').map(x=>{row(x);return {trackId:id(x.trackId),version:id(x.version),mediaMaxMs:nullableInt(x.mediaMaxMs,0,1e12,'media max ms'),reference:optText(x.reference,'track reference')}});
 const cues=arr(input.cues,'cues').map(x=>{row(x);return {cueId:id(x.cueId),trackId:id(x.trackId),version:id(x.version),startMs:nullableInt(x.startMs,-1e12,1e12,'start ms'),endMs:nullableInt(x.endMs,-1e12,1e12,'end ms'),reference:optText(x.reference,'cue timing reference')}});
 const tm=groups(tracks,x=>x.trackId),cm=groups(cues,x=>x.trackId),dup=duplicateSet(cues,x=>x.cueId),refs=duplicateSet(cues.filter(x=>x.reference),x=>x.reference);
 const rows=[...tm].map(([trackId,ts])=>{
  const t=ts[0],cs=cm.get(trackId)||[],reasons=[],valid=[],held=[];
  if(ts.length!==1||!t.reference||t.mediaMaxMs===null||t.mediaMaxMs<=0)reasons.push('track-not-uniquely-evidenced');
  for(const c of cs){
   let r=[];
   if(reasons.length)r.push('track-held');
   if(c.version!==t.version)r.push('track-version-mismatch');
   if(dup.has(c.cueId))r.push('duplicate-cue-id');
   if(c.reference&&refs.has(c.reference))r.push('duplicate-cue-reference');
   if(!c.reference||c.startMs===null||c.endMs===null)r.push('cue-timing-not-evidenced');
   if(c.startMs!==null&&c.endMs!==null&&(c.startMs<0||c.startMs>=c.endMs||t.mediaMaxMs!==null&&c.endMs>t.mediaMaxMs))r.push('invalid-duration-or-out-of-bounds');
   if(r.length)held.push({cueId:c.cueId,reasons:r});else valid.push(c);
  }
  valid.sort((a,b)=>a.startMs-b.startMs||a.endMs-b.endMs||a.cueId.localeCompare(b.cueId));
  const overlaps=[];
  for(let i=0;i<valid.length;i++)for(let j=i+1;j<valid.length&&valid[j].startMs<valid[i].endMs;j++){
   const a=valid[i],b=valid[j],start=Math.max(a.startMs,b.startMs),end=Math.min(a.endMs,b.endMs);
   if(end>start)overlaps.push({cueA:a.cueId,cueB:b.cueId,overlapStartMs:start,overlapEndMs:end,durationMs:end-start});
  }
  if(!cs.length)reasons.push('no-cue-records');
  if(held.length)reasons.push('cue-records-held');
  if(overlaps.length)reasons.push('interval-overlaps');
  return {trackId,version:t.version,status:reasons.length?'hold':'no-overlap-in-supplied-cues',eligibleCueCount:valid.length,held,overlaps,reasons};
 });
 return {rows,unmatchedCueIds:cues.filter(x=>!tm.has(x.trackId)).map(x=>x.cueId),notice:'Timing metadata only on half-open millisecond intervals; no audio playback, dialogue content, subtitles, synchronization or accessibility compliance claim.'};
}
