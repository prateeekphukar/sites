export function object(x, name = 'input') {
  if (!x || typeof x !== 'object' || Array.isArray(x)) throw new Error(name + ' must be an object');
  return x;
}
export function int(x, lo, hi, name) {
  if (!Number.isSafeInteger(x) || x < lo || x > hi) throw new Error(name + ' must be an integer from ' + lo + ' to ' + hi);
  return x;
}
export function str(x, name, max = 200) {
  if (typeof x !== 'string' || !x.trim() || x.length > max) throw new Error(name + ' must be nonempty text (max ' + max + ')');
  return x;
}
export function array(x, name, max = 500) {
  if (!Array.isArray(x) || !x.length || x.length > max) throw new Error(name + ' must contain 1–' + max + ' items');
  return x;
}
