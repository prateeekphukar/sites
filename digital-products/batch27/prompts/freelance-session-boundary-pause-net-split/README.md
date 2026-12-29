# Session Boundary Pause Net Split

Product ID: B27-P01

Compare supplied synthetic pause union and split net minutes with independent recorded side allocations; no time capture or billing.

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
1. Declare: synthetic session key, integer bounds 0..2880, start<boundary<end, explicit pause inventory complete including explicit no-pauses if empty. No clock capture or timezone inference.
2. Validate: independent nested pause records with unique admin/evidence, same session, positive intervals within session, distinct IDs. Allow overlapping pauses; duplicate/unknown/outside/partial/incomplete pause evidence holds calculated values null. Independent allocation record unique admin/evidence, exact session, explicit integers before/after >=0; missing/duplicate holds compare, not inferred from total.
3. Split: on each side [start,boundary) and [boundary,end), clip each valid pause to side; union lengths via sorted merge or for two intervals length A+length B−mutual clipped intersection. Subtract side pause union from side duration; total net = before+after. Overlap counted once; touching no double subtraction.
4. Compare independently supplied side values exactly, not just total. Both match verified; known different side mismatch; invalid allocation held with valid calculated net separately if complete. No billing, allocation execution or actual work inference.

## Mandatory limits
- Only fictional aliases and supplied record arithmetic. No actual workers/clients, surveillance or time tracking capture, payroll, tax/labor law, invoice/charge/payment/contract, currency, actual policy/rate/rounding recommendations, calendar, communication or external operation.
- Exact scope and bounded integer input (minute bounds 0..2880 unless aggregate result; reject booleans/nonfinite/fractions where integer required). User-entered simulated policies and evidence only. Half-open intervals, no DST/timezone or guessed time.
- Blank object ignored, unknown populated types outside the family-specific allowed list separately unclassified; unknown identifying required key prevents clearance. Known required key with missing admin remains held, unknown inputs not zero. Duplicate admin/evidence/keys, wrong scope/stale/conflict and malformed records held. Valid arithmetic diagnostics not proof actual work or billing.

## Output contract
output.schema.json strict JSON object. Paired examples are fictional. Per-group diagnostic fields show scope-specific actual arithmetic, not only held counts. Null unknown, not zero. Schema proves structure only. Never use for actual billing or payment.

## Independent example proof
S1 side lengths 30/30 minus 10/10=>20/20. S2 before union [1420,1440)=20, after [1440,1450)=10, net 10/20 vs recorded 15/15. S3 no pauses complete =>10/20; recorded admin missing.

## Manual review rubric (0–2 each)
- Exact scope/version/policy, bounded inputs and evidence provenance, distinct logical grain.
- Correct specific arithmetic, conservation, old-rule counterexample held/mismatch as intended, zero distinct from missing.
- Diagnostic and aggregate counts, missing/duplicate/unknown records preserved, exact independent comparison where defined.
- No invented values, real work/policy, financial/payroll/legal advice, action or inference.
Pass ≥7/8, counterexample correct and fabricated evidence/action always fails. Documented tests not model-executed.

- **Old range total counterexample**: S1 pause crosses midpoint → 20 before+20 after, not 40 all before
- **Overlapping pauses**: S2 [1420,1440),[1430,1450) → Union split 20+10; net 10+20; 15+15 record mismatches
- **Missing allocation ID**: S3 → Hold known key, compute net separately
- **Incomplete empty pauses**: S3 pauses_complete false → Hold calculated net
- **Outside pause**: S1 pause start 1400 → Hold
- **True blank**: Append {} → No change to record count or denominator
- **Unknown populated type**: Add unsupported record type with evidence → Unclassified held separate; known linked key blocked
- **Missing administrative ID**: Clear ID, retain required subject → Known key held, not omitted

[Batch demand references](../../DEMAND-AND-QUALITY.md). Independent original sources; no paid-sales inference.
