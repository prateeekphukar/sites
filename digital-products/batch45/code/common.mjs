export function object(x,k='input'){if(!x||typeof x!=='object'||Array.isArray(x))throw Error(k+' must be an object');return x}
export function alias(x,k='alias'){if(typeof x!=='string'||!/^[A-Za-z0-9][A-Za-z0-9._:-]{0,79}$/.test(x))throw Error(k+' must be a literal alias (letters, digits, dot, underscore, colon, hyphen; no wildcard)');return x}
export function int(x,min,max,k){if(!Number.isSafeInteger(x)||x<min||x>max)throw Error(k+' must be integer '+min+'..'+max);return x}
export function one(x,values,k){if(!values.includes(x))throw Error(k+' invalid choice');return x}
export function exactArray(x,n,label){if(!Array.isArray(x)||x.length!==n)throw Error(label+' must have exactly '+n+' entries');return x}
export function letters(v,min,max,k){if(typeof v!=='string'||v.length<min||v.length>max||!/^[A-Z]+$/.test(v))throw Error(k+' must have '+min+'..'+max+' uppercase ASCII letters');return v}
export function scopeCheck(x){object(x);alias(x.id,'admin ID');alias(x.scope,'scope');alias(x.version,'version');alias(x.evidence,'evidence');if(x.completeInventory!==true)throw Error('completeInventory must be explicitly true')}
export function grid(x,lo,hi,k){return exactArray(x,4,k).map(r=>exactArray(r,4,k+' row').map(v=>int(v,lo,hi,k+' digit')))}
export function hold(x,fn){object(x);try{scopeCheck(x);return fn()}catch(e){return {status:'held',reason:e.message}}}
export function receipt(r,x,ids,evidence){object(r,'record');const id=alias(r.id,'admin ID'),ev=alias(r.evidence,'record evidence');if(id===x.id||ids.has(id)||evidence.has(ev)||ev===x.evidence)throw Error('duplicate ID or evidence');ids.add(id);evidence.add(ev);if(r.scope!==x.scope||r.version!==x.version)throw Error('wrong record scope/version')}
export function pos(r){return [int(r.row,1,10,'row'),int(r.col,1,10,'col')]}

export function ceilDiv(n,d){return Math.floor((n+d-1)/d)}
export function nonneg(x,k){return int(x,0,1000000,k)}
export function positive(x,k){return int(x,1,1000000,k)}
export function pair(x,k){return exactArray(x,2,k)}


export function distinctAlias(rows,k){const seen=new Set;for(const r of rows){const v=alias(r[k],k);if(seen.has(v))throw Error('duplicate '+k+' alias');seen.add(v)}}
export function unit(x){return one(x.unit,['frame','frame_ms','sample','ms'],'unit')}
export function matchUnit(r,x){if(r.unit!==x.unit)throw Error('wrong unit')}

export function expectUnit(x,k){if(unit(x)!==k)throw Error('wrong unit')}
export function signed(x,k,max=100000000){return int(x,-max,max,k)}

export function exactDiv(n,d,k){if(n%d!==0)throw Error(k+' fractional grams');return n/d}
export function bp(v,k,max=100000){return int(v,0,max,k)}

export function pixels(v,k){return int(v,0,100000,k)}
export function dimension(v,k){return int(v,1,100000,k)}

export function bool(v,k){if(typeof v!=='boolean')throw Error(k+' must be boolean');return v}

export function axis(v,k){return int(v,1,10000,k)}
export function axes(v,k){return exactArray(v,3,k).map((n,i)=>axis(n,k+' '+(i+1)))}

export function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
export function lcm(a,b){return a/gcd(a,b)*b}

export function coord(v,k){return int(v,0,10000,k)}
export function dim(v,k){return int(v,1,10000,k)}

export function day(v,k){return int(v,0,100000,k)}

export function multiple4(v,k){const n=int(v,4,64,k);if(n%4)throw Error(k+' must be multiple of four');return n}

export function claimRecord(r,x,ids,ev){receipt(r,x,ids,ev);matchUnit(r,x);return r}
export function minutes(v,k){return int(v,0,100000,k)}

export function roundHalfUp(n,d){const N=BigInt(n),D=BigInt(d),q=N/D,r=N%D;return Number(q+(2n*r>=D?1n:0n))}
export function frame(v,k){return int(v,0,1000000,k)}
export function rate(r,k){const N=int(r.N,1,60000,k+' N'),D=int(r.D,1,1001,k+' D');return {N,D}}
