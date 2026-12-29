# Gear Return Inspection Record Completeness

**Use case:** Review return quantity and recorded inspection by component, and hold unresolved loans before a human considers reuse.

## Run
From this batch's code directory (Node.js 18+):

`node run.mjs gear-return-inspection-clearance gear-return-inspection-clearance/sample.json`

Copy sample.json into a separate file; replace synthetic aliases and values with private inputs. Module exports `run(input)`, returning an object without side effects. JSON stdout/nonzero error for malformed input. Expected sample results are independently specified in expected.json. Run all tests: `node --test test.mjs`.

## Input
**checkouts[]**: loanId, componentId, expectedUnits positive integer. Each pair unique. **returns[]**: returnId unique, loanId, componentId, returnedUnits integer ≥0 or null, inspection ready-recorded / damage-recorded / not-inspected / unknown, inspectionRef nonblank unique alias or null.

IDs exact trimmed and case-sensitive; capped arrays and validated input. Malformed fields reject input; explicitly missing data uses null as specified. Inputs are supplied records, not verified physical facts.

## Decision logic
Match component pairs by encoded tuple, not delimiters. Sum uniquely identified partial return quantities only when known and checkout pair unique; missing return is null, not assumed zero. Exact total, explicit ready-recorded status for all returns and nonblank distinct inspection references are required for recorded-complete-review. Excess/shortfall, missing or duplicate records, damage/unknown inspection hold. Any held component or an unmatched return component under a loan holds the loan. Unrelated returns separated. Requires a qualified human inspection; never certifies safety, permits reuse, repairs or modifies inventory.

## Worked example and interpretation
Sample L1 body and two separately referenced partial cords total complete; stray MYSTERY component keeps loan held. L2 incomplete quantity, L3 damage-recorded, L4 missing return. Loan-level labels indicate documentation review only.

No network access, account action, file modification, purchase, contact or external system updates. Keep real inputs and outputs private. Synthetic examples only.

![Review diagram](diagram.svg)
