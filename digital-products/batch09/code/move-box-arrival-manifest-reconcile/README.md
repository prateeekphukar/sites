# Move Box Arrival Manifest Reconciliation

**Use case:** Separate planned packing from recorded dispatched boxes and reconcile against arrival receipts.

## Run
From this batch's code directory (Node.js 18+):

`node run.mjs move-box-arrival-manifest-reconcile move-box-arrival-manifest-reconcile/sample.json`

Copy sample.json into a separate file; replace synthetic aliases and values with private inputs. Module exports `run(input)`, returning an object without side effects. JSON stdout/nonzero error for malformed input. Expected sample results are independently specified in expected.json. Run all tests: `node --test test.mjs`.

## Input
**dispatch[]**: boxId, destinationRoom (nullable), state: dispatched / packed / unknown. **arrivals[]**: boxId, actualRoom (nullable), receiptRef (nullable unique receipt alias). Keep receipt refs fictional in shared samples.

IDs exact trimmed and case-sensitive; capped arrays and validated input. Malformed fields reject input; explicitly missing data uses null as specified. Inputs are supplied records, not verified physical facts.

## Decision logic
Groups both inputs by boxId, flags duplicate dispatch/arrival IDs or receipt refs first. Missing room or receipt => hold. A dispatched box with no arrival is missing; arrival without box ID in manifest is unexpected; both records disagree on destination => wrong-room. Only one dispatched record with one recorded arrival and correct room can be matched. Packed/unknown is held. Totals are counts of distinct box IDs, not row counts.

## Worked example and interpretation
Sample: B01 matched, B02 missing, B03 wrong room, B04 packed/held, B05 duplicated arrivals/held, B99 unexpected. Check missing and held records with a person reviewing the move; no status edits or contact performed. A record pair is not proof that the physical box or contents arrived.

No network access, account action, file modification, purchase, contact or external system updates. Keep real inputs and outputs private. Synthetic examples only.

![Review diagram](diagram.svg)
