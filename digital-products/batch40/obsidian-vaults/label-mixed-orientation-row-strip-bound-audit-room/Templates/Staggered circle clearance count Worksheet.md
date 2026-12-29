# Staggered circle clearance count Worksheet

Scope alias: ___ | revision: ___ | unit: mm | administrative ID: ___

Source scope/revision/unit: ___ | observed scope/revision/unit: ___

Source identity: ___ | observed identity: ___ | source evidence: ___ | observed evidence: ___ | root evidence: ___

| Input field | Range | Recorded value |
|---|---|---|
| W | 1..10000 | ___ |
| H | 1..10000 | ___ |
| d | 1..10000 | ___ |
| g | 0..1000 | ___ |
| p | 1..10000 | ___ |
| v | 1..10000 | ___ |
| o | 0..10000 | ___ |


## Independent reconciliation
Require 0<=o<p, p>=d+g, min(o,p-o)^2+v^2>=(d+g)^2, and 2v>=d+g. Reject clearance before calculation. A=0 when W<d, else floor((W-d)/p)+1. B=0 when W<d+o, else floor((W-d-o)/p)+1. R=0 when H<d, else floor((H-d)/v)+1. Total=A*ceil(R/2)+B*floor(R/2). Compare all four recorded claims. Exact boundary equality permitted; invalid clearance has blank results, not a count extrapolated from incompatible geometry.

| Field | Original claim | Derived | Match? |
|---|---|---|---|
| A | ___ | ___ | ___ |
| B | ___ | ___ | ___ |
| R | ___ | ___ | ___ |
| total | ___ | ___ | ___ |

Unknown is not zero. Blank/invalid/duplicate evidence: hold blank; evidence identity and version conflicts block. Valid mismatch: retain arithmetic and review. Correct false within flag remains held. Ready only indicates record agreement. No physical workflow action. [[Home]] · [[Templates/Evidence Exceptions|exceptions]]
