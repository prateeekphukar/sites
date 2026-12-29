export function object(x,k='input'){if(!x||typeof x!=='object'||Array.isArray(x))throw Error(k+' must be an object');return x}
export function alias(x,k='alias'){if(typeof x!=='string'||!x.length||x.length>80||x.trim()!==x)throw Error(k+' must be nonblank text without surrounding whitespace');return x}
export function int(x,min,max,k){if(!Number.isSafeInteger(x)||x<min||x>max)throw Error(k+' must be integer '+min+'..'+max);return x}
export function one(x,values,k){if(!values.includes(x))throw Error(k+' invalid choice');return x}
export function exactArray(x,n,label){if(!Array.isArray(x)||x.length!==n)throw Error(label+' must have exactly '+n+' entries');return x}
export function letters(v,min,max,k){if(typeof v!=='string'||v.length<min||v.length>max||!/^[A-Z]+$/.test(v))throw Error(k+' must have '+min+'..'+max+' uppercase ASCII letters');return v}
export function scopeCheck(x){object(x);alias(x.scope,'scope');alias(x.version,'version');alias(x.evidence,'evidence');if(x.completeInventory!==true)throw Error('completeInventory must be explicitly true')}
export function grid(x,lo,hi,k){return exactArray(x,4,k).map(r=>exactArray(r,4,k+' row').map(v=>int(v,lo,hi,k+' digit')))}
export function hold(x,fn){object(x);try{scopeCheck(x);return fn()}catch(e){return {status:'held',reason:e.message}}}
export function receipt(r,x,ids,evidence){object(r,'record');const id=alias(r.id,'admin ID'),ev=alias(r.evidence,'record evidence');if(ids.has(id)||evidence.has(ev)||ev===x.evidence)throw Error('duplicate ID or evidence');ids.add(id);evidence.add(ev);if(r.scope!==x.scope||r.version!==x.version)throw Error('wrong record scope/version')}
export function pos(r){return [int(r.row,1,10,'row'),int(r.col,1,10,'col')]}

export function ceilDiv(n,d){return Math.floor((n+d-1)/d)}
export function nonneg(x,k){return int(x,0,1000000,k)}
export function positive(x,k){return int(x,1,1000000,k)}
export function pair(x,k){return exactArray(x,2,k)}

export function roster(x,n){const a=exactArray(x,n,'roster').map(v=>alias(v,'team'));if(new Set(a).size!==n)throw Error('duplicate roster alias');return a}
export function member(v,a){const k=alias(v,'participant');if(!a.includes(k))throw Error('unknown participant');return k}
export function score(v,k){return int(v,0,10000,k)}
export function pairKey(a,b){return JSON.stringify([a,b].sort())}
export function game(r,x,roster,ids,ev){receipt(r,x,ids,ev);if(r.state!=='COMPLETED')throw Error('game must be completed');const home=member(r.home,roster),away=member(r.away,roster);if(home===away)throw Error('self game');return {home,away,homeScore:score(r.homeScore,'home score'),awayScore:score(r.awayScore,'away score')}}
export function expectedPairs(a){return a.flatMap((p,i)=>a.slice(i+1).map(q=>[p,q]))}
