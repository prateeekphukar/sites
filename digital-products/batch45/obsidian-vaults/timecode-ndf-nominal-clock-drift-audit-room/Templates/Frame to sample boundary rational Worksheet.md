# Frame to sample boundary rational Worksheet
Scope ___ revision ___ unit frame admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
frame_count independent ID ___ evidence ___
rational_rate independent ID ___ evidence ___
symbolic_sample_rate independent ID ___ evidence ___

| Field | Recorded value | Constraint |
|---|---|---|
| F | ___ | 0..1000000 |
| N | ___ | 1..60000 |
| D | ___ | 1..1001 |
| S | ___ | 1..96000 |

Pure symbolic frame/sample metadata only. n=F*D*S; denominator=N. floor=n//N, rem=n%N, ceil=floor+(rem>0),nearest=floor+(2*rem>=N). Compare denominator, quotient, remainder, ceil, nearest independently. No actual audio or sample processing.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| denom | ___ | ___ | ___ |
| floor | ___ | ___ | ___ |
| rem | ___ | ___ | ___ |
| ceil | ___ | ___ | ___ |
| nearest | ___ | ___ | ___ |

Canonical derived values {"denom":30000,"floor":4804,"rem":24000,"ceil":4805,"nearest":4805}.

Scope alias/admin/group/item IDs and all evidence mutually distinct across roles, exact scope/revision/unit, literal no wildcard. Unknown not zero. Invalid blocked blank; valid mismatch held. No actual media operations. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]
