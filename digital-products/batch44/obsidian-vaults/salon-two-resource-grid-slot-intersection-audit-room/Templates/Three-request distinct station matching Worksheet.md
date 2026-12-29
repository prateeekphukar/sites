# Three-request distinct station matching Worksheet
Scope ___ revision ___ unit assignment admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
request1 independent ID ___ evidence ___
request2 independent ID ___ evidence ___
request3 independent ID ___ evidence ___
station1 independent ID ___ evidence ___
station2 independent ID ___ evidence ___
station3 independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| requestA | ___ | nonblank literal |
| requestB | ___ | nonblank literal |
| requestC | ___ | nonblank literal |
| stationX | ___ | nonblank literal |
| stationY | ___ | nonblank literal |
| stationZ | ___ | nonblank literal |
| AX | ___ | 0 / 1 |
| AY | ___ | 0 / 1 |
| AZ | ___ | 0 / 1 |
| BX | ___ | 0 / 1 |
| BY | ___ | 0 / 1 |
| BZ | ___ | 0 / 1 |
| CX | ___ | 0 / 1 |
| CY | ___ | 0 / 1 |
| CZ | ___ | 0 / 1 |
| claimA | ___ | nonblank literal |
| claimB | ___ | nonblank literal |
| claimC | ___ | nonblank literal |

Require distinct request and station aliases, all six independent identities/evidence and each binary eligibility row explicit. Enumerate all six permutations of the three station aliases. Retain exactly those with eligibility=1 for each corresponding request. Order by declared station X/Y/Z indices, not alias spelling; first=null if no match. Independent claimed assignment must contain all distinct declared stations; eligible only if present among feasible permutations. Do not infer real appointment allocation.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| count | ___ | ___ | ___ |
| permutations | ___ | ___ | ___ |
| first | ___ | ___ | ___ |
| eligible | ___ | ___ | ___ |

Canonical values {"count":2,"permutations":[ ["X","Y","Z"],["Y","Z","X"]],"first":["X","Y","Z"],"eligible":true}.

Admin/group/item IDs unique; evidence all distinct; scope/revision/unit exact. Unknown != zero or explicit no-slot/NONE. Invalid held null; valid mismatch held. No real service, health or booking action. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]

Independent observations:
cell_AX_id ___
cell_AX_evidence ___
cell_AY_id ___
cell_AY_evidence ___
cell_AZ_id ___
cell_AZ_evidence ___
cell_BX_id ___
cell_BX_evidence ___
cell_BY_id ___
cell_BY_evidence ___
cell_BZ_id ___
cell_BZ_evidence ___
cell_CX_id ___
cell_CX_evidence ___
cell_CY_id ___
cell_CY_evidence ___
cell_CZ_id ___
cell_CZ_evidence ___
claim_a_id ___
claim_a_evidence ___
claim_b_id ___
claim_b_evidence ___
claim_c_id ___
claim_c_evidence ___
