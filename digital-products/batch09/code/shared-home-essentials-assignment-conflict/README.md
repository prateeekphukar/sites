# Shared Home Essentials Assignment Conflict

**Use case:** Avoid overlapping or uncovered recorded household setup commitments while keeping personal items outside shared checks.

## Run
From this batch's code directory (Node.js 18+):

`node run.mjs shared-home-essentials-assignment-conflict shared-home-essentials-assignment-conflict/sample.json`

Copy sample.json into a separate file; replace synthetic aliases and values with private inputs. Module exports `run(input)`, returning an object without side effects. JSON stdout/nonzero error for malformed input. Expected sample results are independently specified in expected.json. Run all tests: `node --test test.mjs`.

## Input
**needs[]**: itemId, scope shared/personal, required positive integer, owner (nullable alias). **commitments[]**: commitmentId, itemId, owner (nullable), positive integer quantity, status committed / planned / cancelled / unknown.

IDs exact trimmed and case-sensitive; capped arrays and validated input. Malformed fields reject input; explicitly missing data uses null as specified. Inputs are supplied records, not verified physical facts.

## Decision logic
Group by item ID; duplicated need IDs hold. Shared items need a designated owner. Duplicate commitment IDs, unknown status or missing owner for active commitment hold the row with null count. Only committed units count; planned/cancelled do not. Compare exact quantity and assigned owner, flag multiple owners, owner mismatch, overcommitment and uncovered quantities. Split commitments from same owner with exact quantity may match. Personal-only needs excluded; unmatched commitments listed for separate review.

## Worked example and interpretation
Sample kettle assigned exactly 1, mugs 3 of 4 despite one planned unit, lamp 2 commitments for quantity 1 from different owners, rug lacks owner, pillow is excluded. Review unresolved records before shopping; this is a commitment tracker, not actual purchase receipt, reimbursement or payment authorization.

No network access, account action, file modification, purchase, contact or external system updates. Keep real inputs and outputs private. Synthetic examples only.

![Review diagram](diagram.svg)
