# Two rectangle overlap union Worksheet

Scope alias: ___ | revision: ___ | unit: mm | administrative ID: ___

Source scope/revision/unit: ___ | observed scope/revision/unit: ___

Logical item A (rectangle_a): ___ | evidence: ___

Logical item B (rectangle_b): ___ | evidence: ___

All four identity aliases and five evidence references must be independently distinct, exact group scope/revision/unit.

Source identity: ___ | observed identity: ___ | source evidence: ___ | observed evidence: ___ | root evidence: ___

| Input field | Range | Recorded value |
|---|---|---|
| W | 1..10000 | ___ |
| H | 1..10000 | ___ |
| ax0 | 0..10000 | ___ |
| ay0 | 0..10000 | ___ |
| ax1 | 0..10000 | ___ |
| ay1 | 0..10000 | ___ |
| bx0 | 0..10000 | ___ |
| by0 | 0..10000 | ___ |
| bx1 | 0..10000 | ___ |
| by1 | 0..10000 | ___ |


## Independent reconciliation
Two distinct evidenced rectangles must satisfy 0<=x0<x1<=W, 0<=y0<y1<=H. Half-open boundaries: iw=max(0,min(ax1,bx1)-max(ax0,bx0)), similarly ih. overlap=iw*ih; union=(ax1-ax0)*(ay1-ay0)+(bx1-bx0)*(by1-by0)-overlap; uncovered=W*H-union. Compare five claims separately. Touching is zero overlap, not a collision. No shape/image extraction.

| Field | Original claim | Derived | Match? |
|---|---|---|---|
| iw | ___ | ___ | ___ |
| ih | ___ | ___ | ___ |
| overlap | ___ | ___ | ___ |
| union | ___ | ___ | ___ |
| uncovered | ___ | ___ | ___ |

Unknown is not zero. Blank/invalid/duplicate evidence: hold blank; evidence identity and version conflicts block. Valid mismatch: retain arithmetic and review. Correct false within flag remains held. Ready only indicates record agreement. No physical workflow action. [[Home]] · [[Templates/Evidence Exceptions|exceptions]]
