# Two-ticket reservation release closure Worksheet
Scope alias ___ revision ___ unit count admin ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
ticket1 identity ___ evidence ___
ticket2 identity ___ evidence ___
reserve1 identity ___ evidence ___
reserve2 identity ___ evidence ___
issue1 identity ___ evidence ___
issue2 identity ___ evidence ___
release1 identity ___ evidence ___
release2 identity ___ evidence ___

| Input | Synthetic recorded value | Constraint |
|---|---|---|
| opening | ___ | 0..1000000 |
| res1 | ___ | 0..1000000 |
| res2 | ___ | 0..1000000 |
| iss1 | ___ | 0..1000000 |
| iss2 | ___ | 0..1000000 |
| rel1 | ___ | 0..1000000 |
| rel2 | ___ | 0..1000000 |

Two distinct ticket reservations: res1+res2<=opening; issue+release<=reserve independently on each ticket. onhand=opening−iss1−iss2; held=res1+res2−iss1−iss2−rel1−rel2; unreserved=onhand−held. No transfer between tickets, no actual stock action; compare independent claims.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| onhand | ___ | ___ | ___ |
| held | ___ | ___ | ___ |
| unreserved | ___ | ___ | ___ |

Administrative ID, group and all nested IDs independently distinct; all evidence distinct, literal aliases only, exact scope/revision/unit; unknown not zero. No real repair, stock, estimates or authorization. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]

opening_id: ___
opening_evidence: ___
Opening record independently identified/evidenced from each reserve, issue and release.
