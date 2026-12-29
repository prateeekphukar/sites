export function object(x,k='input'){if(!x||typeof x!=='object'||Array.isArray(x))throw new Error(k+' must be an object');return x}
export function str(x,k,max=200){if(typeof x!=='string'||!x.trim()||x.length>max)throw new Error(k+' must be nonblank text up to '+max+' characters');return x.trim()}
export function id(x,k='ID'){return str(x,k,80)}
export function version(x,k='version'){return str(x,k,80)}
export function arr(x,k,min=0,max=500){if(!Array.isArray(x)||x.length<min||x.length>max)throw new Error(k+' must contain '+min+'–'+max+' entries');return x}
export function int(x,lo,hi,k){if(!Number.isSafeInteger(x)||x<lo||x>hi)throw new Error(k+' must be an integer from '+lo+' to '+hi);return x}
export function bool(x,k){if(typeof x!=='boolean')throw new Error(k+' must be boolean');return x}
export function one(x,allowed,k){if(!allowed.includes(x))throw new Error(k+' must be one of '+allowed.join(', '));return x}
export function uniqueMap(list,key){let m=new Map;for(const x of list){let k=key(x);if(m.has(k))throw new Error('duplicate ID: '+k);m.set(k,x)}return m}
