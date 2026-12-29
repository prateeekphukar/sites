# Revised estimate line decision crosswalk Worksheet
Scope alias ___ revision ___ unit line admin ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
current1 identity ___ evidence ___
current2 identity ___ evidence ___
current3 identity ___ evidence ___
prior1 identity ___ evidence ___
prior2 identity ___ evidence ___
prior3 identity ___ evidence ___

| Input | Synthetic recorded value | Constraint |
|---|---|---|
| c1 | ___ | nonblank literal |
| c2 | ___ | nonblank literal |
| c3 | ___ | nonblank literal |
| cf1 | ___ | nonblank literal |
| cf2 | ___ | nonblank literal |
| cf3 | ___ | nonblank literal |
| p1 | ___ | nonblank literal |
| p2 | ___ | nonblank literal |
| p3 | ___ | nonblank literal |
| pf1 | ___ | nonblank literal |
| pf2 | ___ | nonblank literal |
| pf3 | ___ | nonblank literal |
| decision1 | ___ | accepted / declined / pending |
| decision2 | ___ | accepted / declined / pending |
| decision3 | ___ | accepted / declined / pending |

Current aliases and prior aliases each distinct. Three current lines use exact literal aliases and fingerprints; join to prior decision by alias, not row position. No alias match → unmatched; fingerprint differs → changed (even if prior decision accepted); same fingerprint and accepted → unchanged_accepted; same fingerprint and declined/pending → nonaccepted. All four categories mutually exclusive; compare classification for all three and counts. This is historical crosswalk only; no current approval or estimate advice. A matched prior row is not an authorization.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| class1 | ___ | ___ | ___ |
| class2 | ___ | ___ | ___ |
| class3 | ___ | ___ | ___ |
| unchanged | ___ | ___ | ___ |
| changed | ___ | ___ | ___ |
| unmatched | ___ | ___ | ___ |
| nonaccepted | ___ | ___ | ___ |

Administrative ID, group and all nested IDs independently distinct; all evidence distinct, literal aliases only, exact scope/revision/unit; unknown not zero. No real repair, stock, estimates or authorization. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]

Changed, unmatched or nonaccepted lines stay review-held even if accurate. Never current approval.

prior_version: ___
prior_recorded_version: ___
current_line_version: ___
Declared prior_version must differ from current revision; prior_recorded_version must equal prior_version, current_line_version must exactly equal revision. Prior evidence is a historical group, not current approval.
