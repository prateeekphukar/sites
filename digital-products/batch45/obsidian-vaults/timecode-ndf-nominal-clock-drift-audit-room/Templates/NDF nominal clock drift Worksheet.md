# NDF nominal clock drift Worksheet
Scope ___ revision ___ unit frame admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
nominal_rate independent ID ___ evidence ___
actual_rate independent ID ___ evidence ___
frame_count independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| F | ___ | 0..1000000 |
| r | ___ | 24 / 30 / 60 |
| mode | ___ | NDF |
| actual_N | ___ | 1..60000 |
| actual_D | ___ | 1001 |

Require actual_N=r*1000, actual_D=1001, explicit NDF. nominal_ms=round(F*1000/r), actual_ms=round(F*1001*1000/(r*1000)); drift=actual_ms−nominal_ms signed. Half-up exact nonnegative rational; no real clock/device adjustment.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| nominal_ms | ___ | ___ | ___ |
| actual_ms | ___ | ___ | ___ |
| drift | ___ | ___ | ___ |

Canonical derived values {"nominal_ms":3600000,"actual_ms":3603600,"drift":3600}.

Scope alias/admin/group/item IDs and all evidence mutually distinct across roles, exact scope/revision/unit, literal no wildcard. Unknown not zero. Invalid blocked blank; valid mismatch held. No actual media operations. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]
