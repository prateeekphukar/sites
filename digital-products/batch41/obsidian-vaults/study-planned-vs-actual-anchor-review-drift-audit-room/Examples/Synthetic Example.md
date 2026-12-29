# Worked examples
## Planned vs actual anchor review drift
Inputs: `{"D":10,"i1":3,"i2":7,"C":15}`

Expected arithmetic: `{"F":13,"N":20,"R":22,"drift":2}`

Boundary: `{"C":12}` → `{"F":13,"N":20,"R":19,"drift":-1}`.

Require actual C>=D and distinct planned-anchor/actual-review identities and evidence. Derive F=D+i1,N=F+i2,R=C+i2,drift=R-N. Preserve signed drift; early actual review may be negative. Compare all four claims independently. No date recommendation.

## Deadline backward spacing slack
Inputs: `{"E":40,"b":2,"g1":7,"g2":3,"S":26}`

Expected arithmetic: `{"r1":28,"r2":35,"r3":38,"slack":2,"feasible":true}`

Boundary: `{"S":29}` → `{"r1":28,"r2":35,"r3":38,"slack":-1,"feasible":false}`.

Derive r3=E-b,r2=r3-g2,r1=r2-g1,slack=r1-S. feasible=(slack>=0). Negative derived days are allowed in abstract arithmetic. Truthful infeasibility is needs_information, not ready; no scheduling advice.

[[Home]]
