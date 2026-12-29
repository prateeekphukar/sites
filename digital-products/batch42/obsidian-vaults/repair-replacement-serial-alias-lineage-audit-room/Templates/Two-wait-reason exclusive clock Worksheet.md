# Two-wait-reason exclusive clock Worksheet
Scope alias ___ revision ___ unit minute admin ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
approval_wait identity ___ evidence ___
parts_wait identity ___ evidence ___

| Input | Synthetic recorded value | Constraint |
|---|---|---|
| H | ___ | 1..1000000 |
| a0 | ___ | 0..1000000 |
| a1 | ___ | 0..1000000 |
| p0 | ___ | 0..1000000 |
| p1 | ___ | 0..1000000 |

Positive horizon H, two separately evidenced half-open wait intervals [a0,a1),[p0,p1) contained within [0,H]; endpoints allowed equal for explicit zero duration. both=max(0,min(a1,p1)−max(a0,p0)); approval_only=a1−a0−both; parts_only=p1−p0−both; union=approval_only+parts_only+both; neither=H−union; partition=union+neither. Don't double-count concurrent time; no actual scheduling, estimates or diagnosis.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| approval_only | ___ | ___ | ___ |
| parts_only | ___ | ___ | ___ |
| both | ___ | ___ | ___ |
| neither | ___ | ___ | ___ |
| union | ___ | ___ | ___ |
| partition | ___ | ___ | ___ |

Administrative ID, group and all nested IDs independently distinct; all evidence distinct, literal aliases only, exact scope/revision/unit; unknown not zero. No real repair, stock, estimates or authorization. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]



