export function object(x,k='input'){if(!x||typeof x!=='object'||Array.isArray(x))throw new Error(k+' must be an object');return x}
export function str(x,k,max=200){if(typeof x!=='string'||!x.trim()||x.length>max)throw new Error(k+' must be nonblank text up to '+max+' characters');return x.trim()}
export function id(x,k='ID'){return str(x,k,80)}
export function version(x,k='version'){return str(x,k,80)}
export function arr(x,k,min=0,max=500){if(!Array.isArray(x)||x.length<min||x.length>max)throw new Error(k+' must contain '+min+'–'+max+' entries');return x}
export function int(x,lo,hi,k){if(!Number.isSafeInteger(x)||x<lo||x>hi)throw new Error(k+' must be an integer from '+lo+' to '+hi);return x}
export function bool(x,k){if(typeof x!=='boolean')throw new Error(k+' must be boolean');return x}
export function one(x,allowed,k){if(!allowed.includes(x))throw new Error(k+' must be one of '+allowed.join(', '));return x}
export function uniqueMap(list,key){let m=new Map;for(const x of list){let k=key(x);if(m.has(k))throw new Error('duplicate ID: '+k);m.set(k,x)}return m}
export function date(x,k='date'){
 const s=str(x,k,10); if(!/^\d{4}-\d{2}-\d{2}$/.test(s))throw Error(k+' must be YYYY-MM-DD');
 const t=Date.parse(s+'T00:00:00Z');if(!Number.isFinite(t)||new Date(t).toISOString().slice(0,10)!==s)throw Error(k+' invalid date');return s
}
export function instant(x,k='time'){
 const s=str(x,k,25),m=/^(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?(Z|[+-]\d{2}:\d{2})$/.exec(s);
 if(!m)throw Error(k+' requires ISO date with Z or explicit offset');date(m[1],k);
 if(+m[2]>23||+m[3]>59||+(m[4]||0)>59)throw Error(k+' invalid clock time');
 if(m[5]!=='Z'&&(+m[5].slice(1,3)>23||+m[5].slice(4)>59))throw Error(k+' invalid offset');
 const t=Date.parse(s);if(!Number.isFinite(t))throw Error(k+' invalid instant');return t
}
export function optText(x,k,max=200){return x===undefined||x===null||x===''?null:str(x,k,max)}
export function interval(x,k='interval'){object(x,k);const start=instant(x.start,k+' start'),end=instant(x.end,k+' end');if(end<=start)throw Error(k+' end must exceed start');return {start,end}}
export function ids(x,k){const list=arr(x,k,0,100).map(v=>id(v,k));uniqueMap(list,v=>v);return list}
export function groups(list,key){const map=new Map();for(const x of list){const k=key(x);if(!map.has(k))map.set(k,[]);map.get(k).push(x)}return map}
export function row(x,k){return object(x,k)}
export function duplicateSet(rows,key){return new Set([...groups(rows,key)].filter(([,v])=>v.length>1).map(([k])=>k))}
export function nullableInt(x,lo,hi,k){return x===null||x===undefined?null:int(x,lo,hi,k)}
export function distinct(xs){return [...new Set(xs)]}
export function optInstant(x,k){return x===null||x===undefined?null:instant(x,k)}
export function tuple(...x){return JSON.stringify(x)}
export function iso(t){return t===null?null:new Date(t).toISOString()}
export function countBy(rows,key){const out={};for(const row of rows){const k=key(row);out[k]=(out[k]||0)+1}return out}
export function pct(n,d){return d===0?null:Math.round(n/d*10000)/100}
export function amount(x,k,max=1e9){if(x===null||x===undefined)return null;if(typeof x!=='number'||!Number.isFinite(x)||x<0||x>max)throw Error(k+' must be a finite nonnegative number ≤'+max);return x}
export function rounded(x){return Math.round(x*1e6)/1e6}
export function significant(x){return x===0?0:Number(x.toPrecision(12))}
export function alias(v,k='alias'){const s=id(v,k);if(s!==v)throw Error(k+' must not have surrounding whitespace');return s}
export function blank(v){return v===undefined||v===null||v===''}
export function records(x,k){return arr(x,k).map(v=>object(v,k)).filter(v=>Object.values(v).some(w=>!blank(w)))}
export function uniqueAliases(x,k){return new Set(ids(x,k))}
export function requiredFlag(x){return bool(x,'required')}
export function heldCount(rows){return rows.filter(r=>r.status==='held').length}
export function recordType(r,expected){if(r.type!==expected)throw Error('unknown record type')}
export function logical(r,fields){return fields.every(f=>typeof r[f]==='string'&&r[f].trim()===r[f]&&r[f]!=='')}
export function keyOf(r,fields){return tuple(...fields.map(f=>r[f]??null))}
export function errorRow(i,e){return {index:i+1,status:'held',reason:e.message}}
export function scaledAmount(v,k,max=1e9,whole=false){if(typeof v!=='number'||!Number.isFinite(v)||v<0||v>max||Math.abs(v*1000-Math.round(v*1000))>1e-6||(whole&&!Number.isInteger(v)))throw Error(k+' must be nonnegative, bounded, '+(whole?'whole':'at most three decimals'));return Math.round(v*1000)}

export function minute(v,k){return int(v,0,2880,k)}
export function minuteInterval(r,k){const a=minute(r.start,k+' start'),b=minute(r.end,k+' end');if(b<=a)throw Error(k+' must have positive duration');return [a,b]}
export function intersection(a,b){return Math.max(0,Math.min(a[1],b[1])-Math.max(a[0],b[0]))}
export function unionLength(intervals,window){const clipped=intervals.map(([a,b])=>[Math.max(a,window[0]),Math.min(b,window[1])]).filter(([a,b])=>b>a).sort((x,y)=>x[0]-y[0]);let total=0,current=null;for(const [a,b] of clipped){if(!current)current=[a,b];else if(a<=current[1])current[1]=Math.max(current[1],b);else{total+=current[1]-current[0];current=[a,b]}}return total+(current?current[1]-current[0]:0)}

export function inventory(x,type,validate){
 object(x); const scope=alias(x.scope,'scope'),version=alias(x.version,'version'),complete=bool(x.completeInventory,'completeInventory');alias(x.policyEvidence,'policyEvidence');
 const required=ids(x.required,'required logical aliases');const list=records(x.records,'records'), known=new Set(required);
 const unclassifiedHeld=list.filter(r=>!logical(r,['item'])).length,extras=list.filter(r=>logical(r,['item'])&&!known.has(r.item)).map(r=>r.item);
 const by=groups(list,r=>r.item),dups=duplicateSet(list,r=>r.id),receipts=duplicateSet(list,r=>r.evidence);
 const rows=required.map(item=>{const matches=by.get(item)||[];try{
 if(matches.length!==1)throw Error(matches.length?'duplicate logical record':'missing logical record');
 const r=matches[0];recordType(r,type);alias(r.id,'admin ID');alias(r.evidence,'evidence');
 if(dups.has(r.id)||receipts.has(r.evidence)||r.evidence===x.policyEvidence)throw Error('duplicate ID or evidence');
 if(r.scope!==scope||r.version!==version)throw Error('wrong scope/version');
 return {item,status:'verified',...validate(r)};
 }catch(e){return {item,status:'held',reason:e.message}}});
 return {required:required.length,rows,extras,unclassifiedHeld,eligible:complete&&required.length>0&&!extras.length&&!unclassifiedHeld&&rows.every(r=>r.status==='verified')};
}
export function ratio(n,d){return d?{numerator:n,denominator:d,bps:Math.floor(n*10000/d)}:null}
export function points(v,k='points'){return int(v,0,100000,k)}
export function maximum(v){return int(v,1,100000,'max')}
export function score(r){const max=maximum(r.max),earned=int(r.earned,0,max,'earned');return {earned,max}}
export function receipt(x){alias(x.recordedEvidence,'recorded evidence');if(x.recordedScope!==x.scope||x.recordedVersion!==x.version)throw Error('wrong recorded scope/version');if(x.recordedEvidence===x.policyEvidence||x.records.some(r=>r.evidence===x.recordedEvidence))throw Error('reused recorded evidence')}
