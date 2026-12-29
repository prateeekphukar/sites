# Mixed orientation row-strip bound Worksheet

Scope alias: ___ | revision: ___ | unit: mm | administrative ID: ___

Source scope/revision/unit: ___ | observed scope/revision/unit: ___

Source identity: ___ | observed identity: ___ | source evidence: ___ | observed evidence: ___ | root evidence: ___

| Input field | Range | Recorded value |
|---|---|---|
| W | 1..10000 | ___ |
| H | 1..10000 | ___ |
| a | 1..10000 | ___ |
| b | 1..10000 | ___ |
| g | 0..1000 | ___ |


## Independent reconciliation
Count horizontal capacity cN=floor((W+g)/(a+g)), cR=floor((W+g)/(b+g)). Homogeneous row counts are limited to six: YN=cN*min(6,floor((H+g)/(b+g))), YR=cR*min(6,floor((H+g)/(a+g))). Enumerate i from zero through min(6,floor((H+g)/(b+g))); restrict i=0 when cN=0. For each i set j=min(6,floor((H+g-i*(b+g))/(a+g))); use j=0 when cR=0. Score i*cN+j*cR. Choose greatest score, tie lowest i. This is a restricted strip bound, not arbitrary packing. Compare all five independently supplied claims; never infer claims from outputs.

| Field | Original claim | Derived | Match? |
|---|---|---|---|
| YN | ___ | ___ | ___ |
| YR | ___ | ___ | ___ |
| i | ___ | ___ | ___ |
| j | ___ | ___ | ___ |
| total | ___ | ___ | ___ |

Unknown is not zero. Blank/invalid/duplicate evidence: hold blank; evidence identity and version conflicts block. Valid mismatch: retain arithmetic and review. Correct false within flag remains held. Ready only indicates record agreement. No physical workflow action. [[Home]] · [[Templates/Evidence Exceptions|exceptions]]
