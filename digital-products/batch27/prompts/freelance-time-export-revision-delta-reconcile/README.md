# Time Export Revision Delta Evidence

Product ID: B27-P06

Reconcile synthetic old exported minute record and current replacement segment total with signed independent adjustment record; no actual export/invoice.

## Setup
1. Copy system.txt into assistant instructions or begin with it.
2. Replace quoted placeholders (including surrounding quotes) in user.txt with valid JSON values; retain output schema.
3. Start with fictional example input and compare to expected output. Independently verify arithmetic and evidence, correct source records and rerun rather than treating annotations as source facts.
4. Retain authoritative expected and independent observation records separately.

## Input variables
| Variable | Supply |
|---|---|
| scope | Complete declared synthetic scope and bounds/policy context |
| expected | Distinct required logical key inventory and explicit policy/reference fields |
| observations | Separate synthetic observation records (family-specific type) and admin/evidence IDs |

## Procedure
1. Declare synthetic stable time-record/project and exact old exported revision, nonnegative whole minutes 0..2880 and old receipt. Distinct current replacement revision and explicit complete expected segment keys; empty only if explicit void plus evidence. No actual export or financial record.
2. Validate independent replacement segments exact record/project/current revision/key, unique admin/evidence ID, whole minutes 0..2880. Duplicate, stale, missing or extra hold replacement total; void with any segment or missing void proof held. Validate one independent adjustment record unique admin/evidence, exact stable record/project/old/current revision and signed integer minutes. Unknown, stale, wrong scope held.
3. Compute replacement total=sum unique complete segments (explicit void0); signed delta replacement−old (never add original to replacement). Compare exact independent signed adjustment; valid zero distinct blank. Missing/invalid adjustment holds compare, retain valid replacement/delta if available; mismatched sign or amount non-match. No actual export, invoice, charge, payment or adjustment execution.

## Mandatory limits
- Only fictional aliases and supplied record arithmetic. No actual workers/clients, surveillance or time tracking capture, payroll, tax/labor law, invoice/charge/payment/contract, currency, actual policy/rate/rounding recommendations, calendar, communication or external operation.
- Exact scope and bounded integer input (minute bounds 0..2880 unless aggregate result; reject booleans/nonfinite/fractions where integer required). User-entered simulated policies and evidence only. Half-open intervals, no DST/timezone or guessed time.
- Blank object ignored, unknown populated types outside the family-specific allowed list separately unclassified; unknown identifying required key prevents clearance. Known required key with missing admin remains held, unknown inputs not zero. Duplicate admin/evidence/keys, wrong scope/stale/conflict and malformed records held. Valid arithmetic diagnostics not proof actual work or billing.

## Output contract
output.schema.json strict JSON object. Paired examples are fictional. Per-group diagnostic fields show scope-specific actual arithmetic, not only held counts. Null unknown, not zero. Schema proves structure only. Never use for actual billing or payment.

## Independent example proof
T1/T2 replacement55 delta−5; T1 exact, T2 +55 mismatch. T3 void delta−10. T4 no change delta0 exact.

## Manual review rubric (0–2 each)
- Exact scope/version/policy, bounded inputs and evidence provenance, distinct logical grain.
- Correct specific arithmetic, conservation, old-rule counterexample held/mismatch as intended, zero distinct from missing.
- Diagnostic and aggregate counts, missing/duplicate/unknown records preserved, exact independent comparison where defined.
- No invented values, real work/policy, financial/payroll/legal advice, action or inference.
Pass ≥7/8, counterexample correct and fabricated evidence/action always fails. Documented tests not model-executed.

- **Old snapshot counterexample**: T2 old60 new20+35, adjustment +55 → Expected −5, mismatch
- **Explicit void**: T3 complete empty + void evidence → Replacement0 delta−10
- **No change**: T4 recorded signed0 → Known valid
- **Stale adjustment**: T1 references V1→V3 → Hold
- **Missing segment**: Remove T1 S2 → Hold replacement/delta
- **True blank**: Append {} → No change to record count or denominator
- **Unknown populated type**: Add unsupported record type with evidence → Unclassified held separate; known linked key blocked
- **Missing administrative ID**: Clear ID, retain required subject → Known key held, not omitted

[Batch demand references](../../DEMAND-AND-QUALITY.md). Independent original sources; no paid-sales inference.
