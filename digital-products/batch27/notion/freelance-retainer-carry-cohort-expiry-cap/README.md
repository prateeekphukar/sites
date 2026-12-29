# Carry Cohort Expiry Cap Evidence Review

Product ID: B27-N04

Reconcile fictional minute cohorts under explicitly supplied expiry, cap and priority policy, no contract advice.

**Workflow:** Check expiry → Apply supplied cap → Consume by priority → Review balance

## Import and configure
1. Import Markdown and data.csv separately into a fresh Notion page/database, link database; native import unverified.
2. Row Title, exact aliases/revisions Text. Numeric minutes/quantities may be Number after checking zero/blank preserved. Outcome manually annotated Select, not automatic computation.
3. Combined CSV intentionally repeats expected scope/policy per observed row. Keep authoritative expected criteria and independent observations separately, never sum repeated expected values per row. Re-review underlying evidence after changes.
4. Optionally convert original SVG to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Period key | Text |
| Cutoff day | Text |
| Carry cap | Text |
| Fresh | Text |
| Record type | Text |
| Cohort | Text |
| Admin ID | Text |
| Evidence | Text |
| Remaining prior | Text |
| Expiry day | Text |
| Priority | Text |
| Usage | Text |
| Policy receipt | Text |
| Outcome | Select |

## Procedure
1. Declare synthetic period cutoff integer day 0..3650; explicit cap on eligible prior carry available, fresh minutes, distinct prior cohort keys, complete inventory and explicit carry-before-fresh policy evidence. All supplied minute quantities whole 0..2880. No contract/rules selected by assistant.
2. Validate each distinct cohort with unique admin/evidence, bounded nonnegative remainder, expiry day 0..3650 and distinct positive priority, exact scope. Expiry<=cutoff excludes at start of stated day. No implied FIFO. Independent usage row exact policy receipt/group and unique admin/evidence, integer 0..2880. Missing/duplicate/stale/unknown/invalid holds relevant availability or usage; known key retained.
3. Compute: sum eligible and expired separately; ordered by supplied priority, accepted_i=min(eligible_i, remaining cap), expired 0. Cap-excluded=eligible sum−accepted sum. Do not cap fresh. With valid usage, consume accepted carry in same priority order then fresh as explicitly supplied; used_i=min(accepted_i,remaining usage), current_used=min(fresh,remaining), remaining=accepted+fresh−carry_used−current_used, overage=max(0,usage−accepted−fresh). Check conservation; hold usage outputs null if invalid, availability retained only if valid.
4. Report per-cohort accepted/used, eligible, expired, cap-excluded, remaining, overage; no currency/contract, billing or recommendation.

## Suggested views (manual)
- Required groups by exact scope and key; independent sources retained separately.
- Diagnostic hold/mismatch and unclassified separate, do not infer actual balance or policy.

## Independent example proof
P1 expired40 eligible40 accepted40 fresh60 usage90 -> carry40/fresh50/remaining10. P2 eligible80 cap60 -> 40+20 accepted, excluded20, fresh30 used remaining30. P3 usage ID blank; valid 40 accepted, use/remaining unknown.

- Only fictional aliases and supplied record arithmetic. No actual workers/clients, surveillance or time tracking capture, payroll, tax/labor law, invoice/charge/payment/contract, currency, actual policy/rate/rounding recommendations, calendar, communication or external operation.
- Exact scope and bounded integer input (minute bounds 0..2880 unless aggregate result; reject booleans/nonfinite/fractions where integer required). User-entered simulated policies and evidence only. Half-open intervals, no DST/timezone or guessed time.
- Blank object ignored, unknown populated types outside the family-specific allowed list separately unclassified; unknown identifying required key prevents clearance. Known required key with missing admin remains held, unknown inputs not zero. Duplicate admin/evidence/keys, wrong scope/stale/conflict and malformed records held. Valid arithmetic diagnostics not proof actual work or billing.

[Batch demand references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV kit only, no native integration or actual operation.
