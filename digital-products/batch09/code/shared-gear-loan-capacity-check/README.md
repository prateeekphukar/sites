# Shared Gear Loan Capacity Check

**Use case:** Identify quantity conflicts across confirmed, overlapping loans for each equipment pool.

## Run
From this batch's code directory (Node.js 18+):

`node run.mjs shared-gear-loan-capacity-check shared-gear-loan-capacity-check/sample.json`

Copy sample.json into a separate file; replace synthetic aliases and values with private inputs. Module exports `run(input)`, returning an object without side effects. JSON stdout/nonzero error for malformed input. Expected sample results are independently specified in expected.json. Run all tests: `node --test test.mjs`.

## Input
**pools[]**: poolId, usableUnits integer 0–100000. **loans[]**: loanId, poolId, start/end strict ISO timestamp with Z or offset, units positive integer, status confirmed / requested / cancelled / unknown. Supply only relevant time horizon and current recorded usable pool quantities.

IDs exact trimmed and case-sensitive; capped arrays and validated input. Malformed fields reject input; explicitly missing data uses null as specified. Inputs are supplied records, not verified physical facts.

## Decision logic
Aggregate events by pool and instant, summing +units at start and −units at end. Sorted unique event boundaries produce piecewise constant occupancy on [start,end) intervals; touching intervals do not overlap. Peak compares *all simultaneous confirmed units*, not merely pairs. minimumHeadroom = usableUnits − peak (may be negative). Report exact over-capacity intervals and shortfall. Duplicate pool/loan IDs or unknown statuses hold entire affected pool, invalid interval/quantities reject malformed input; unmatched pool loan IDs separate. No booking or approval; no evidence of physical stock is checked.

## Worked example and interpretation
Sample CAM capacity 3: L1=2 from 09–11, L2=2 from 10–12, L3=1 from 11–13. Peak 4 at 10–11, shortage 1; adjacent MIC loans peak exactly 2. Requested loans excluded, unknown TRI held. Independently compare real records with physical stock before acting.

No network access, account action, file modification, purchase, contact or external system updates. Keep real inputs and outputs private. Synthetic examples only.

![Review diagram](diagram.svg)
