# Two-axis reference anisotropy Worksheet

Scope alias: ___ | revision: ___ | unit: mm | administrative ID: ___

Source scope/revision/unit: ___ | observed scope/revision/unit: ___

Logical item A (horizontal_reference): ___ | evidence: ___

Logical item B (vertical_reference): ___ | evidence: ___

All four identity aliases and five evidence references must be independently distinct, exact group scope/revision/unit.

Source identity: ___ | observed identity: ___ | source evidence: ___ | observed evidence: ___ | root evidence: ___

| Input field | Range | Recorded value |
|---|---|---|
| tx | 1..10000 | ___ |
| ty | 1..10000 | ___ |
| mx | 1..10000 | ___ |
| my | 1..10000 | ___ |
| t | 0..10000 | ___ |


## Independent reconciliation
Require distinct horizontal/vertical reference identities and evidence and positive target/observed spans. xb=floor(10000*mx/tx), yb=floor(10000*my/ty). Cross=abs(mx*ty-my*tx), denom=tx*ty. within=(cross*10000<=t*denom). Compare each signed-independent claimed metric, including boolean; don't compare floored ratios for threshold. Even accurate claims outside tolerance are held; no calibration or corrective settings.

| Field | Original claim | Derived | Match? |
|---|---|---|---|
| xb | ___ | ___ | ___ |
| yb | ___ | ___ | ___ |
| cross | ___ | ___ | ___ |
| denom | ___ | ___ | ___ |
| within | ___ | ___ | ___ |

Unknown is not zero. Blank/invalid/duplicate evidence: hold blank; evidence identity and version conflicts block. Valid mismatch: retain arithmetic and review. Correct false within flag remains held. Ready only indicates record agreement. No physical workflow action. [[Home]] · [[Templates/Evidence Exceptions|exceptions]]
