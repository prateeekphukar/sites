# Three-segment rational rounding drift Worksheet
Scope ___ revision ___ unit frame admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
source_rate independent ID ___ evidence ___
destination_rate independent ID ___ evidence ___
segment1 independent ID ___ evidence ___
segment2 independent ID ___ evidence ___
segment3 independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| src_N | ___ | 1..60000 |
| src_D | ___ | 1..1001 |
| dst_N | ___ | 1..60000 |
| dst_D | ___ | 1..1001 |
| F1 | ___ | 0..1000000 |
| F2 | ___ | 0..1000000 |
| F3 | ___ | 0..1000000 |

Ratio numerator dst_N*src_D denominator src_N*dst_D. Round each F_i*ratio independently half-up using quotient/remainder, then sum. Aggregate round (F1+F2+F3)*ratio once. delta=sum−aggregate signed; compare vector and all claims. Never round rates before arithmetic. No actual retiming.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| rounded | ___ | ___ | ___ |
| sum | ___ | ___ | ___ |
| aggregate | ___ | ___ | ___ |
| delta | ___ | ___ | ___ |

Canonical derived values {"rounded":[3,3,3],"sum":9,"aggregate":8,"delta":1}.

Scope alias/admin/group/item IDs and all evidence mutually distinct across roles, exact scope/revision/unit, literal no wildcard. Unknown not zero. Invalid blocked blank; valid mismatch held. No actual media operations. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]
