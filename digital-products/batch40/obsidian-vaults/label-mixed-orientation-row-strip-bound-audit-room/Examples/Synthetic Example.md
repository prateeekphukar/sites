# Worked examples
## Mixed orientation row-strip bound
Input fields: `{"W":100,"H":100,"a":60,"b":35,"g":0}`

Expected recorded calculation: `{"YN":2,"YR":2,"i":1,"j":1,"total":3}`

Counterexample: `{"W":100,"H":100,"a":120,"b":120,"g":0}` → `{"YN":0,"YR":0,"i":0,"j":0,"total":0}`.

Count horizontal capacity cN=floor((W+g)/(a+g)), cR=floor((W+g)/(b+g)). Homogeneous row counts are limited to six: YN=cN*min(6,floor((H+g)/(b+g))), YR=cR*min(6,floor((H+g)/(a+g))). Enumerate i from zero through min(6,floor((H+g)/(b+g))); restrict i=0 when cN=0. For each i set j=min(6,floor((H+g-i*(b+g))/(a+g))); use j=0 when cR=0. Score i*cN+j*cR. Choose greatest score, tie lowest i. This is a restricted strip bound, not arbitrary packing. Compare all five independently supplied claims; never infer claims from outputs.

## Staggered circle clearance count
Input fields: `{"W":100,"H":100,"d":20,"g":0,"p":20,"v":18,"o":10}`

Expected recorded calculation: `{"A":5,"B":4,"R":5,"total":23}`

Counterexample: `{"W":100,"H":100,"d":20,"g":0,"p":20,"v":18,"o":0}` → `{"A":null,"B":null,"R":null,"total":null}`.

Require 0<=o<p, p>=d+g, min(o,p-o)^2+v^2>=(d+g)^2, and 2v>=d+g. Reject clearance before calculation. A=0 when W<d, else floor((W-d)/p)+1. B=0 when W<d+o, else floor((W-d-o)/p)+1. R=0 when H<d, else floor((H-d)/v)+1. Total=A*ceil(R/2)+B*floor(R/2). Compare all four recorded claims. Exact boundary equality permitted; invalid clearance has blank results, not a count extrapolated from incompatible geometry.

[[Home]]
