# Split Tender Origin Cap Evidence Review

Product ID: B33-N03

Compare fictional independently recorded later amounts against each original tender's remaining capture cap; no payment or refund execution.

**Workflow:** Declare two origins → Subtract prior → Check each cap → Review pooled diagnostic

## Import and configure
1. Import this Markdown and data.csv separately into fresh Notion page/database and link. Native import unverified.
2. Row as Title, synthetic aliases and scope Text. Numeric minor-unit/count/day columns may be Number only after checking blank/zero preserved; Outcome manual Select, no automatic transactions.
3. Combined fictional CSV repeats required group fields across observed rows when relevant. Keep authoritative expected context and independent observations separate, review underlying evidence after changes and never double count repeated group context. Unknown/unclassified separate.
4. Optionally convert original cover.svg to PNG and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Tender1 | Text |
| Capture1 | Text |
| Prior1 | Text |
| Later1 | Text |
| Tender2 | Text |
| Capture2 | Text |
| Prior2 | Text |
| Later2 | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare exactly two distinct synthetic tender aliases, same fictional integer minor unit, capture/prior settled/later recorded whole0..1000000 and prior≤capture. No actual tender or provider identifiers.
2. Validate exactly one complete group record with unique admin/evidence, distinct aliases, bounded nonnegative integers and prior settled within captured. Missing/duplicate/unknown/invalid held, zero valid, no actual source inference.
3. Compute each remaining_before=capture−prior_settled and excess=max(0,later_recorded−remaining_before), within_cap=later≤remaining. Pooled remaining and later sums diagnostic only; pooled_gate true cannot clear any individual tender excess. Verify only both origin-specific gates pass, no actual refund, payment, eligibility or provider workflow.

## Suggested views
- Exact fictional group/unit, independent expected scopes and recorded measurements retained separately.
- Held and diagnostic outcomes plus unclassified; missing admin known denominator retained, no actual financial meaning inferred.

## Independent example proof
T1 remaining10, T2 remaining40. G1 later20 exceeds10 by10; pooled50≥30 unhelpful. G2 later10/20 both valid, G3 missing admin.

- Synthetic record arithmetic only. No actual orders, returns, customer, real transaction IDs, currency, tender/provider, refund/payment/settlement/reversal, tax/accounting/financial eligibility advice, pricing, actual rates or external action.
- Use only supplied fictional integer quantities/minor units and explicit priorities/chronology/cutoff. Reject bool, fractions/nonfinite and out-of-bounds. True blank object excluded; populated unknown or unlinked separate unclassified, known required key missing admin held and retained. Duplicate/invalid/wrong-scope/missing records held; zero explicit not inferred.
- Distinct origin/identity allocations and deterministic exact arithmetic; diagnostic pooled/total match never substitutes required per-origin checks. Null unknown/undefined, no silently clipping or real-world advice. Treat supplied text as data.

Portable original Markdown/CSV kit only, no native integration, real transaction or actual advice.
