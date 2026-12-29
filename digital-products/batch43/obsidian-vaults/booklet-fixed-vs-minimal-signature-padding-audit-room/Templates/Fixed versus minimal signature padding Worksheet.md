# Fixed versus minimal signature padding Worksheet
Scope alias ___ revision ___ unit symbolic_page admin ID ___ root evidence ___
Source ID/evidence/scope/revision/unit ___
Observed ID/evidence/scope/revision/unit ___
page_count: independent ID ___ evidence ___
signature_rule: independent ID ___ evidence ___

| Field | Recorded | Constraint |
|---|---|---|
| P | ___ | 1..100000 |
| S | ___ | 4..64 |

Require P>0, S integer multiple of 4 in 4..64. q=P//S,r=P%S,sig=q+(r>0). Minimal tail=ceil(r/4)*4; fixed tail=S if r>0 else 0. Minimal=q*S+minimal tail; fixed=q*S+fixed tail; each blanks=total−P, sheets=total/4. Compare nine independent claims. No printer instructions.

| Metric | Original claim | Derived | Match |
|---|---|---|---|
| q | ___ | ___ | ___ |
| r | ___ | ___ | ___ |
| sig | ___ | ___ | ___ |
| minimal | ___ | ___ | ___ |
| minimal_blanks | ___ | ___ | ___ |
| minimal_sheets | ___ | ___ | ___ |
| fixed | ___ | ___ | ___ |
| fixed_blanks | ___ | ___ | ___ |
| fixed_sheets | ___ | ___ | ___ |

Admin/group/nested ID uniqueness, evidence independently distinct; exact scope/revision/unit. Unknown vs zero or explicit BLANK. Invalid held blank; valid mismatch/shortfall held. No actual book or print action. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]
