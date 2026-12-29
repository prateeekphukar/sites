# 24h single rollover duration Worksheet
Scope ___ revision ___ unit frame admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
start_label independent ID ___ evidence ___
end_label independent ID ___ evidence ___
wrap_evidence independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| start | ___ | 0..2073599 |
| end | ___ | 0..2073599 |
| wrap | ___ | explicit true/false |
| nominal | ___ | 24 |
| mode | ___ | NDF |

Day index bound 24*3600*24−1=2073599. Require wrap true exactly when end<start, false otherwise. normalized_end=end+2073600 if wrap else end; exclusive=normalized_end-start; inclusive=exclusive+1. No automatic rollover assumption or actual media action.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| normalized_end | ___ | ___ | ___ |
| exclusive | ___ | ___ | ___ |
| inclusive | ___ | ___ | ___ |

Canonical derived values {"normalized_end":2073601,"exclusive":2,"inclusive":3}.

Scope alias/admin/group/item IDs and all evidence mutually distinct across roles, exact scope/revision/unit, literal no wildcard. Unknown not zero. Invalid blocked blank; valid mismatch held. No actual media operations. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]
