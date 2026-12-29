# Service Session Unit Reconciliation

Product ID: B08-P03

Reconcile supplied allowance against distinct verified completed session units for one package, with pending, voided, duplicated/unknown and overage holds. Unit accounting only; no financial charge, credit redemption or account action.

**Text workflow diagram:** Verify allowance → Count distinct completed → Compute unit gap → Hold exceptions

## Use this prompt

1. Copy `system.txt` into instructions, or paste as normal instructions if no separate field exists.
2. Copy `user.txt` and replace all placeholders with actual values as valid JSON. The schema is embedded and supplied separately as `output.schema.json`.
3. Review every output against actual evidence and rubric. Samples are fictional authored examples, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `package` | Synthetic package alias, applicable period, allowance source/version and amount/unit measure. |
| `session_rows` | Array of distinct session IDs, package reference, occurred time/period, recorded status, comparable units and evidence reference. |
| `definitions` | Supplied definition for completed units, pending/voided states and duplicate resolution rules. |
| `constraints` | Unit comparison only. No money, real customer data, refunds, billing or service account modification. |

## Procedure

1. Verify allowance source, package/version and comparable unit definition. Inspect period, observed completed evidence and duplicated IDs.
2. Count only distinct completed verified session units that belong to package/window. Hold pending, unresolved duplicates, future or ambiguous records; list voided separately.
3. Compute raw comparison, remaining and over-allowance from supplied allowance. Explain data gaps and hold any overage; do not allocate it to a particular session without supplied rules.
4. Produce manual reconciliation next steps; do not modify actual credits or infer payments.

## Guardrails and privacy

- Use only supplied verified allowance for applicable package/window; missing allowance is unknown, not zero. Units must be comparable and nonnegative.
- Count each distinct verified completed session ID once; unresolved repeated/conflicting IDs are held, not deducted. Future/unknown/pending units separate; voided excluded.
- Reported remaining = max(0, allowance − verified distinct completed units); overage = max(0, verified distinct completed units − allowance). If allowance unknown, both null. Overage is held discrepancy, not authorized consumption.
- No entitlement guarantees, bills, money, charge, grant/redeem/revoke actual credits, booking changes or customer communication.

## Failure fallback

Missing or incomparable allowance/units, conflicts or unknown state require partial review. Keep unsupported metrics null, isolate affected rows and do not alter records.

## Illustrative example

See `example.input.json` and `example.output.json`. No live model inference, account or integration tests.

## Manual scoring rubric (0–2 each)

0 = missing/incorrect; 1 = partial; 2 = fully achieved. Pass only at least 7/8 and no failed guardrail. Invented material facts, unauthorized external actions, privacy breach or unsafe advice automatically fail review.

- Allowance, applicable period and evidence correctly identified.
- Distinct completed units counted without pending/voided/duplicate holds.
- Remaining/overage arithmetic and null limitations correct.
- No money, account changes, redemption, booking or communication.

## Test scenarios (not executed against a model)

- **Allowance missing:** Two completed units but no supplied allowance → expected: Remaining and overage null, unknown allowance.
- **Duplicate conflict:** Same ID completed and pending → expected: Hold distinct unresolved ID; do not count.
- **Overage:** Allowance 2, verified completed 3 → expected: Remaining 0 and overage 1 held; do not charge or adjust.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4583181195/tutoring-business-tracker-session-log): not reopened or copied. Workflow, prompt, schema and examples are original; no demand or revenue claims.
