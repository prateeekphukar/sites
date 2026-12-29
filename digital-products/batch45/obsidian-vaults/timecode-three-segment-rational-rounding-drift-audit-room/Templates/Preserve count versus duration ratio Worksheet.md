# Preserve count versus duration ratio Worksheet
Scope ___ revision ___ unit frame admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
source_rate independent ID ___ evidence ___
destination_rate independent ID ___ evidence ___
frame_count independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| F | ___ | 0..1000000 |
| src_N | ___ | 1..60000 |
| src_D | ___ | 1..1001 |
| dst_N | ___ | 1..60000 |
| dst_D | ___ | 1..1001 |

Exact rational half-up quotient/remainder: target=round(F*src_D*dst_N/(src_N*dst_D)); src_ms=round(F*src_D*1000/src_N); unchanged_ms=round(F*dst_D*1000/dst_N); delta=unchanged_ms−src_ms. Compare four claims; no actual media conversion.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| target | ___ | ___ | ___ |
| src_ms | ___ | ___ | ___ |
| unchanged_ms | ___ | ___ | ___ |
| delta | ___ | ___ | ___ |

Canonical derived values {"target":25025,"src_ms":1001000,"unchanged_ms":960000,"delta":-41000}.

Scope alias/admin/group/item IDs and all evidence mutually distinct across roles, exact scope/revision/unit, literal no wildcard. Unknown not zero. Invalid blocked blank; valid mismatch held. No actual media operations. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]
