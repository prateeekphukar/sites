# Two-resource grid slot intersection Worksheet
Scope ___ revision ___ unit minute admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
staff_window independent ID ___ evidence ___
station_window independent ID ___ evidence ___
grid independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| staff0 | ___ | 0..100000 |
| staff1 | ___ | 0..100000 |
| station0 | ___ | 0..100000 |
| station1 | ___ | 0..100000 |
| D | ___ | 1..100000 |
| g | ___ | 1..100000 |
| o | ___ | 0..100000 |

Require 0<=staff0<staff1 and 0<=station0<station1. lo=max starts, hi=min ends; enumerate grid starts o+k*g for integer k>=0 with unrestricted nonnegative origin o, start>=lo and start+D<=hi. Count and earliest/latest (null if none). Grid candidates not actual availability; compare independent claims. Zero grid invalid.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| lo | ___ | ___ | ___ |
| hi | ___ | ___ | ___ |
| count | ___ | ___ | ___ |
| earliest | ___ | ___ | ___ |
| latest | ___ | ___ | ___ |

Canonical values {"lo":25,"hi":90,"count":3,"earliest":30,"latest":60}.

Admin/group/item IDs unique; evidence all distinct; scope/revision/unit exact. Unknown != zero or explicit no-slot/NONE. Invalid held null; valid mismatch held. No real service, health or booking action. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]

Independent observations:
origin_id ___
origin_evidence ___
duration_id ___
duration_evidence ___
