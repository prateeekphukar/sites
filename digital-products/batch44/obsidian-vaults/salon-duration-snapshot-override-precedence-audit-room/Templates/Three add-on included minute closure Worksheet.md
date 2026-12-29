# Three add-on included minute closure Worksheet
Scope ___ revision ___ unit minute admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
base independent ID ___ evidence ___
addon1 independent ID ___ evidence ___
addon2 independent ID ___ evidence ___
addon3 independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| B | ___ | 0..100000 |
| e1 | ___ | 0 / 1 |
| e2 | ___ | 0 / 1 |
| e3 | ___ | 0 / 1 |
| i1 | ___ | 0 / 1 |
| i2 | ___ | 0 / 1 |
| i3 | ___ | 0 / 1 |
| q1 | ___ | 0..100000 |
| q2 | ___ | 0..100000 |
| q3 | ___ | 0..100000 |
| u1 | ___ | 0..100000 |
| u2 | ___ | 0..100000 |
| u3 | ___ | 0..100000 |

Three distinct add-on aliases/evidence, explicit binary eligibility and included flag, quantity and unit minutes. If any quantity>0 with eligibility=0 hold. For each eligible selected qty, extras=0 if included else qty*unit; added=sum extras, total=B+added, selected=sum quantities, included=sum quantities on included lines. Compare entire vector and scalar claims. Zero qty valid. No service recommendations.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| extras | ___ | ___ | ___ |
| added | ___ | ___ | ___ |
| total | ___ | ___ | ___ |
| selected | ___ | ___ | ___ |
| included | ___ | ___ | ___ |

Canonical values {"extras":[0,10,0],"added":10,"total":50,"selected":3,"included":1}.

Admin/group/item IDs unique; evidence all distinct; scope/revision/unit exact. Unknown != zero or explicit no-slot/NONE. Invalid held null; valid mismatch held. No real service, health or booking action. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]
