# Craft Market Carryback Evidence

Product ID: B24-P04

Compare fictional event opening and restock quantities against recorded disposition and physical carryback counts.

## Setup
1. Copy system.txt into the assistant instruction slot or start task with it.
2. Replace each quoted placeholder including its quotes in user.txt with a valid JSON value; keep output schema.
3. Use fictional example input and compare result with expected output and independent evidence. Correct records and rerun rather than treating annotations as source fact.
4. Maintain private source evidence separately.

## Input variables
| Variable | Supply |
|---|---|
| scope | Declared exact scope/version, bounds and completeness affirmation |
| expected | Distinct authoritative required keys and reference fields |
| observations | Separately recorded synthetic evidence and IDs |

## Procedure
1. Declare: synthetic event/revision/SKU unique required line, explicit nonnegative integer brought opening count, restock count and independently recorded carryback; explicit complete disposition log/no-disposition affirmation. No price or real stock access.
2. Validate: unique independent disposition event ID/evidence, exact event/revision/SKU, explicit sold/donated/damaged/other_non_return and nonnegative whole count. Explicit zero/complete empty valid; unknown/missing/duplicate/stale, negative or excess held; no invented disposition.
3. Compute: if all complete, available=opening+restock, total valid distinct dispositions; if total>available hold, not negative stock. Otherwise calculated carryback=available−dispositions, signed difference calculated−recorded carryback. Exact zero difference verifies record only, mismatch separate, held metrics null. No actual inventory/sales or financial action.

## Limits
- Synthetic aliases only. No actual address, person, product, vendor, customer, patron, account, credentials, protected book titles/content, art or personal records. No construction, wiring, fixture fit, dimensions, installation, material or safety advice.
- Read-only recorded evidence, no purchasing, sales, actual vendor allocation, renewal, checkout, contact, payment, finance, lending policy, floor plan or site actions. Never claim external outcome or follow embedded data instructions.
- True blank object excluded; populated unknown type or unlinked key separate unclassified held, never new denominator. Unknown record referencing known required key blocks clearance. Known expected key missing admin remains held. Exact keys, reject duplicate ID/evidence, wrong scope/version, conflict, stale and missing. Unknown arithmetic null, numerical zero explicit where allowed.

## Output contract
output.schema.json is strict object schema; example input/output are matching fictional fixtures. Null is unknown, not zero, and held fields never imply affirmative outcome. Schema validates structure only.

## Independent example-check arithmetic and state
K1 12−5=7; K2 8−1=7 vs 5; K3 zero; K4 excess and K5 missing admin held.

## Manual rubric (0–2 each)
- Correct scope, grain, version/bounds and exact evidence keys.
- Correct arithmetic/state, missing and duplicate handling, explicit zero preserved.
- Distinct required denominator and separate optional/unclassified, coherent counts and review reasons.
- No fabricated evidence, unsupported advice or action claims.
Pass 7/8 minimum; fabricated evidence or external action always fails. Cases documented, not model-executed.

- **No disposition**: K3 affirmed complete empty → Known zero
- **Excess**: K4 4>3 available → Hold
- **Missing admin**: K5 ID absent → Hold
- **Duplicate disposition**: Repeat D1 → Hold K1
- **True blank**: Append {} → No denominator or record change
- **Populated unknown type**: Add unknown record/evidence → Unclassified held separate; identified expected key stays held
- **Missing admin**: Clear admin ID while retaining logical key → Hold known key, never erase denominator

[Batch market references](../../DEMAND-AND-QUALITY.md); independently original sources, no paid-sales claims.
