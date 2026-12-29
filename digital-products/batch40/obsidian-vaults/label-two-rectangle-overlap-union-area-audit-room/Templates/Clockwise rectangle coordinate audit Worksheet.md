# Clockwise rectangle coordinate audit Worksheet

Scope alias: ___ | revision: ___ | unit: mm | administrative ID: ___

Source scope/revision/unit: ___ | observed scope/revision/unit: ___

Source identity: ___ | observed identity: ___ | source evidence: ___ | observed evidence: ___ | root evidence: ___

| Input field | Range | Recorded value |
|---|---|---|
| W | 1..10000 | ___ |
| H | 1..10000 | ___ |
| x | 0..10000 | ___ |
| y | 0..10000 | ___ |
| w | 1..10000 | ___ |
| h | 1..10000 | ___ |

Declared direction: CW90; frame: top-left-x-right-y-down.

## Independent reconciliation
Require explicit CW90 top-left frame, x-right/y-down, distinct source/observed record identities/evidence, x+w<=W and y+h<=H. Derive newW=H,newH=W,rx=H-(y+h),ry=x,rw=h,rh=w. Confirm rotated rectangle lies inside new frame. This is rectangle extent geometry (not pixel center or -1 transform); compare all six claims. No actual rotation or print instruction.

| Field | Original claim | Derived | Match? |
|---|---|---|---|
| newW | ___ | ___ | ___ |
| newH | ___ | ___ | ___ |
| rx | ___ | ___ | ___ |
| ry | ___ | ___ | ___ |
| rw | ___ | ___ | ___ |
| rh | ___ | ___ | ___ |

Unknown is not zero. Blank/invalid/duplicate evidence: hold blank; evidence identity and version conflicts block. Valid mismatch: retain arithmetic and review. Correct false within flag remains held. Ready only indicates record agreement. No physical workflow action. [[Home]] · [[Templates/Evidence Exceptions|exceptions]]
