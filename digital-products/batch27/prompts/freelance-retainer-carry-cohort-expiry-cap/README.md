# Carry Cohort Expiry Cap Evidence

Product ID: B27-P05

Reconcile fictional minute cohorts under explicitly supplied expiry, cap and priority policy, no contract advice.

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
1. Declare synthetic period cutoff integer day 0..3650; explicit cap on eligible prior carry available, fresh minutes, distinct prior cohort keys, complete inventory and explicit carry-before-fresh policy evidence. All supplied minute quantities whole 0..2880. No contract/rules selected by assistant.
2. Validate each distinct cohort with unique admin/evidence, bounded nonnegative remainder, expiry day 0..3650 and distinct positive priority, exact scope. Expiry<=cutoff excludes at start of stated day. No implied FIFO. Independent usage row exact policy receipt/group and unique admin/evidence, integer 0..2880. Missing/duplicate/stale/unknown/invalid holds relevant availability or usage; known key retained.
3. Compute: sum eligible and expired separately; ordered by supplied priority, accepted_i=min(eligible_i, remaining cap), expired 0. Cap-excluded=eligible sum−accepted sum. Do not cap fresh. With valid usage, consume accepted carry in same priority order then fresh as explicitly supplied; used_i=min(accepted_i,remaining usage), current_used=min(fresh,remaining), remaining=accepted+fresh−carry_used−current_used, overage=max(0,usage−accepted−fresh). Check conservation; hold usage outputs null if invalid, availability retained only if valid.
4. Report per-cohort accepted/used, eligible, expired, cap-excluded, remaining, overage; no currency/contract, billing or recommendation.

## Mandatory limits
- Only fictional aliases and supplied record arithmetic. No actual workers/clients, surveillance or time tracking capture, payroll, tax/labor law, invoice/charge/payment/contract, currency, actual policy/rate/rounding recommendations, calendar, communication or external operation.
- Exact scope and bounded integer input (minute bounds 0..2880 unless aggregate result; reject booleans/nonfinite/fractions where integer required). User-entered simulated policies and evidence only. Half-open intervals, no DST/timezone or guessed time.
- Blank object ignored, unknown populated types outside the family-specific allowed list separately unclassified; unknown identifying required key prevents clearance. Known required key with missing admin remains held, unknown inputs not zero. Duplicate admin/evidence/keys, wrong scope/stale/conflict and malformed records held. Valid arithmetic diagnostics not proof actual work or billing.

## Output contract
output.schema.json strict JSON object. Paired examples are fictional. Per-group diagnostic fields show scope-specific actual arithmetic, not only held counts. Null unknown, not zero. Schema proves structure only. Never use for actual billing or payment.

## Independent example proof
P1 expired40 eligible40 accepted40 fresh60 usage90 -> carry40/fresh50/remaining10. P2 eligible80 cap60 -> 40+20 accepted, excluded20, fresh30 used remaining30. P3 usage ID blank; valid 40 accepted, use/remaining unknown.

## Manual review rubric (0–2 each)
- Exact scope/version/policy, bounded inputs and evidence provenance, distinct logical grain.
- Correct specific arithmetic, conservation, old-rule counterexample held/mismatch as intended, zero distinct from missing.
- Diagnostic and aggregate counts, missing/duplicate/unknown records preserved, exact independent comparison where defined.
- No invented values, real work/policy, financial/payroll/legal advice, action or inference.
Pass ≥7/8, counterexample correct and fabricated evidence/action always fails. Documented tests not model-executed.

- **Old raw balance counterexample**: P1 expiry day cutoff excludes 40; P2 both eligible capped60 → P1 remaining10 vs P2 remaining30 despite raw carry80 each
- **Expiry boundary**: P1 C1 expiry=10 cutoff10 → Expired
- **Priority**: Swap P2 priorities → Accepted distribution changes by supplied order
- **Missing usage ID**: P3 → Known availability, usage outputs null
- **Overage**: P1 usage120 → 20 overage, remaining0
- **True blank**: Append {} → No change to record count or denominator
- **Unknown populated type**: Add unsupported record type with evidence → Unclassified held separate; known linked key blocked
- **Missing administrative ID**: Clear ID, retain required subject → Known key held, not omitted

[Batch demand references](../../DEMAND-AND-QUALITY.md). Independent original sources; no paid-sales inference.
