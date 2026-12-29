export function object(x,key='input'){if(!x||typeof x!=='object'||Array.isArray(x))throw new Error(key+' must be an object');return x}
export function int(x,lo,hi,key){if(!Number.isSafeInteger(x)||x<lo||x>hi)throw new Error(key+' must be an integer from '+lo+' to '+hi);return x}
export function string(x,key,max=200){if(typeof x!=='string'||!x.trim()||x.length>max)throw new Error(key+' must be nonblank text up to '+max+' characters');return x}
export function arr(x,key,min=1,max=500){if(!Array.isArray(x)||x.length<min||x.length>max)throw new Error(key+' must contain '+min+'–'+max+' entries');return x}
