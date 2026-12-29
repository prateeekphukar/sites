# Three-service precedence parallel span Worksheet
Scope ___ revision ___ unit minute admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
serviceA independent ID ___ evidence ___
serviceB independent ID ___ evidence ___
serviceC independent ID ___ evidence ___
resourceAB independent ID ___ evidence ___
resourceC independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| s | ___ | 0..100000 |
| A | ___ | 1..100000 |
| B | ___ | 1..100000 |
| C | ___ | 1..100000 |
| AB_resource | ___ | nonblank literal |
| C_resource | ___ | nonblank literal |
| observed_Bstart | ___ | 0..100000 |

A precedes B on declared resource, C starts at s on distinct independently evidenced resource. Aend=s+A,Bstart=Aend,Bend=Bstart+B,Cend=s+C,elapsed=max(Bend,Cend)-s,sum=A+B+C,overlap=min(A+B,C). Explicit observed Bstart compared independently; false held. No real service schedule or duration advice.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| Aend | ___ | ___ | ___ |
| Bstart | ___ | ___ | ___ |
| Bend | ___ | ___ | ___ |
| Cend | ___ | ___ | ___ |
| elapsed | ___ | ___ | ___ |
| sum | ___ | ___ | ___ |
| overlap | ___ | ___ | ___ |
| observed_match | ___ | ___ | ___ |

Canonical values {"Aend":30,"Bstart":30,"Bend":65,"Cend":50,"elapsed":55,"sum":95,"overlap":40,"observed_match":true}.

Admin/group/item IDs unique; evidence all distinct; scope/revision/unit exact. Unknown != zero or explicit no-slot/NONE. Invalid held null; valid mismatch held. No real service, health or booking action. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]

Independent observations:
observed_Bstart_id ___
observed_Bstart_evidence ___
