# Worked examples
## Accessory custody partition
Inputs `{"i1":5,"r1":2,"t1":1,"o1":2,"i2":3,"r2":3,"t2":0,"o2":0,"i3":2,"r3":0,"t3":1,"o3":1}`

Expected `{"balance1":0,"balance2":0,"balance3":0,"excess1":0,"excess2":0,"excess3":0,"within":true}`

Counterexample `{"r1":3,"r2":2}` → `{"balance1":-1,"balance2":1,"balance3":0,"excess1":1,"excess2":0,"excess3":0,"within":false}`.

For each of three distinct accessory aliases, intake i, returned r, explicitly documented retained t, outstanding o, all nonnegative integers with independent evidence. balance=i-r-t-o; excess=max(0,-balance); within all balances zero. No netting across aliases; explicit zero for each category required. A truthful discrepancy stays held. No custody transfer or retention advice.

## Revised estimate line decision crosswalk
Inputs `{"c1":"L-A","c2":"L-B","c3":"L-C","cf1":"F-A","cf2":"F-B2","cf3":"F-C","p1":"L-C","p2":"L-A","p3":"L-B","pf1":"F-C","pf2":"F-A","pf3":"F-B","decision1":"pending","decision2":"accepted","decision3":"accepted"}`

Expected `{"class1":"unchanged_accepted","class2":"changed","class3":"nonaccepted","unchanged":1,"changed":1,"unmatched":0,"nonaccepted":1}`

Counterexample `{"c3":"L-D"}` → `{"class1":"unchanged_accepted","class2":"changed","class3":"unmatched","unchanged":1,"changed":1,"unmatched":1,"nonaccepted":0}`.

Current aliases and prior aliases each distinct. Three current lines use exact literal aliases and fingerprints; join to prior decision by alias, not row position. No alias match → unmatched; fingerprint differs → changed (even if prior decision accepted); same fingerprint and accepted → unchanged_accepted; same fingerprint and declined/pending → nonaccepted. All four categories mutually exclusive; compare classification for all three and counts. This is historical crosswalk only; no current approval or estimate advice. A matched prior row is not an authorization.

[[Home]]
