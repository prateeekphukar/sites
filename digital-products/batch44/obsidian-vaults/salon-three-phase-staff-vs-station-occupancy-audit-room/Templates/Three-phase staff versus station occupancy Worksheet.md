# Three-phase staff versus station occupancy Worksheet
Scope ___ revision ___ unit minute admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
active independent ID ___ evidence ___
gap_release independent ID ___ evidence ___
finish independent ID ___ evidence ___
closure independent ID ___ evidence ___
staff independent ID ___ evidence ___
station independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| s | ___ | 0..100000 |
| A | ___ | 1..100000 |
| G | ___ | 0..100000 |
| F | ___ | 1..100000 |
| C | ___ | 0..100000 |
| release_evidenced | ___ | true |

Synthetic durations: active A, released gap G, finishing F, closure C. Require explicit release evidence, including zero release. Gap=[s+A,s+A+G), end=s+A+G+F+C, station=A+G+F+C, staff=A+F+C, released=G. Verify all independent claims; no assumptions about service timing or real availability.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| gap_start | ___ | ___ | ___ |
| gap_end | ___ | ___ | ___ |
| end | ___ | ___ | ___ |
| station | ___ | ___ | ___ |
| staff | ___ | ___ | ___ |
| released | ___ | ___ | ___ |

Canonical values {"gap_start":25,"gap_end":55,"end":70,"station":60,"staff":30,"released":30}.

Admin/group/item IDs unique; evidence all distinct; scope/revision/unit exact. Unknown != zero or explicit no-slot/NONE. Invalid held null; valid mismatch held. No real service, health or booking action. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]
