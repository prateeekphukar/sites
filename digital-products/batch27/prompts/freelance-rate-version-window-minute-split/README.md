# Rate Version Window Point Evidence

Product ID: B27-P04

Compute fictional point arithmetic split by effective version windows only; not currency or actual fee.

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
1. Declare exact synthetic client/project/session bounds integer 0..2880 and two distinct explicit version keys, complete pair affirmation. Windows half-open; points/minute fictional nonnegative integer user-entered values (zero valid, blank unknown), no currency/rate advice.
2. Validate exactly one distinct evidenced window per expected version, unique admin/ref, exact group/client/project/version, valid bounds and point value. Clip to session; only intersection contributes. Duplicate/unknown/outside bounds/wrong scope/incomplete held. Independent recorded breakdown if supplied requires unique ID/ref exact version keys, nonnegative minutes and points and total; missing separate unrecorded.
3. Compute each clipped duration, overlap intersection, covered union d1+d2−overlap, gap=session duration−union. Require no gap or overlap and exactly one version per session minute; otherwise hold contribution points and total null, but show clipped lengths and union diagnostics. Zero rate valid.
4. Multiply each clipped duration×its version points, total sum only valid complete coverage; compare independent version minutes/points and total exactly if provided. Verified only matched valid evidence; missing record hold comparison, no actual fee/currency/rate or billing.

## Mandatory limits
- Only fictional aliases and supplied record arithmetic. No actual workers/clients, surveillance or time tracking capture, payroll, tax/labor law, invoice/charge/payment/contract, currency, actual policy/rate/rounding recommendations, calendar, communication or external operation.
- Exact scope and bounded integer input (minute bounds 0..2880 unless aggregate result; reject booleans/nonfinite/fractions where integer required). User-entered simulated policies and evidence only. Half-open intervals, no DST/timezone or guessed time.
- Blank object ignored, unknown populated types outside the family-specific allowed list separately unclassified; unknown identifying required key prevents clearance. Known required key with missing admin remains held, unknown inputs not zero. Duplicate admin/evidence/keys, wrong scope/stale/conflict and malformed records held. Valid arithmetic diagnostics not proof actual work or billing.

## Output contract
output.schema.json strict JSON object. Paired examples are fictional. Per-group diagnostic fields show scope-specific actual arithmetic, not only held counts. Null unknown, not zero. Schema proves structure only. Never use for actual billing or payment.

## Independent example proof
S1 30×2+30×3=150. S2 clip 40+30−10=60 union, overlap10 => null points. S3 30×0+30×3=90.

## Manual review rubric (0–2 each)
- Exact scope/version/policy, bounded inputs and evidence provenance, distinct logical grain.
- Correct specific arithmetic, conservation, old-rule counterexample held/mismatch as intended, zero distinct from missing.
- Diagnostic and aggregate counts, missing/duplicate/unknown records preserved, exact independent comparison where defined.
- No invented values, real work/policy, financial/payroll/legal advice, action or inference.
Pass ≥7/8, counterexample correct and fabricated evidence/action always fails. Documented tests not model-executed.

- **Old all-latest counterexample**: S1 split 0–30 at2, 30–60 at3 → 150 not 180
- **Overlap**: S2 overlap 30–40 → 10 contested, total null
- **Explicit zero rate**: S3 V1 0 → Valid 0 contribution
- **Gap**: Shift S1 V2 start40 → Gap10 hold
- **Wrong recorded split**: Change S1 breakdown minutes → Mismatch
- **True blank**: Append {} → No change to record count or denominator
- **Unknown populated type**: Add unsupported record type with evidence → Unclassified held separate; known linked key blocked
- **Missing administrative ID**: Clear ID, retain required subject → Known key held, not omitted

[Batch demand references](../../DEMAND-AND-QUALITY.md). Independent original sources; no paid-sales inference.
