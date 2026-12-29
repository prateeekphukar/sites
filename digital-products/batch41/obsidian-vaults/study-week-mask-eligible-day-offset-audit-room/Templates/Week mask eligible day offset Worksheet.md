# Week mask eligible day offset Worksheet

Scope alias: ___ revision: ___ unit: day admin: ___ root evidence: ___
Source ID/evidence/scope/revision/unit: ___
Observed ID/evidence/scope/revision/unit: ___


| Input | Range | Recorded |
|---|---|---|
| D | 0..100000 | ___ |
| K | 1..1000 | ___ |
| f0 | 0..1 | ___ |
| f1 | 0..1 | ___ |
| f2 | 0..1 | ___ |
| f3 | 0..1 | ___ |
| f4 | 0..1 | ___ |
| f5 | 0..1 | ___ |
| f6 | 0..1 | ___ |

Seven ordered explicit binary flags indexed 0..6; m=sum positive. Count strictly after D (never count D itself). q=floor((K-1)/m),r=(K-1)%m+1; h=rth allowed offset 1..7 where mask[(D+offset)%7]=1; elapsed=7q+h,due=D+elapsed. Compare five claims independently. No actual date or availability inference.

| Metric | Original claim | Derived value | Match |
|---|---|---|---|
| m | ___ | ___ | ___ |
| q | ___ | ___ | ___ |
| r | ___ | ___ | ___ |
| elapsed | ___ | ___ | ___ |
| due | ___ | ___ | ___ |

All group/item IDs and evidence distinct; exact scope/revision/unit. Unknown not zero. Invalid held blank; truthful boundary failure held. No actual schedule. [[Home]] · [[Templates/Evidence Exceptions|Exceptions]]
