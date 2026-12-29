# Moving Item Condition Evidence Pair

**Use case:** Pair recorded observations of the same item before and after a move, surfacing missing or contradictory evidence.

## Run
From this batch's code directory (Node.js 18+):

`node run.mjs move-item-condition-evidence-pair move-item-condition-evidence-pair/sample.json`

Copy sample.json into a separate file; replace synthetic aliases and values with private inputs. Module exports `run(input)`, returning an object without side effects. JSON stdout/nonzero error for malformed input. Expected sample results are independently specified in expected.json. Run all tests: `node --test test.mjs`.

## Input
**items[]**: itemId aliases. **evidence[]**: itemId, phase before/after, ref (nullable evidence alias), recordedAt (nullable ISO timestamp with Z/offset), condition undamaged-recorded / wear-recorded / damage-recorded / unknown. No real photograph URLs or personal details.

IDs exact trimmed and case-sensitive; capped arrays and validated input. Malformed fields reject input; explicitly missing data uses null as specified. Inputs are supplied records, not verified physical facts.

## Decision logic
For each declared item, requires exactly one before and one after record, distinct nonblank reference values across all evidence, known labels and strictly later after timestamp. Duplicate items/evidence, missing or unknown fields, chronology problems are held. Compare only valid label pairs; unchanged labels are same-recorded-condition, changes are condition-change-review in either direction. Unique item count is coverage denominator; no item count yields null. Unrelated evidence item IDs listed separately.

## Worked example and interpretation
Sample I01 unchanged, I02 changed from undamaged-recorded to damage-recorded, I03 missing after, I04 unknown; coverage 2 of 4 = 50%. Inspect source evidence independently; the utility never opens photos, determines physical damage, liability, value, policy coverage or claims.

No network access, account action, file modification, purchase, contact or external system updates. Keep real inputs and outputs private. Synthetic examples only.

![Review diagram](diagram.svg)
