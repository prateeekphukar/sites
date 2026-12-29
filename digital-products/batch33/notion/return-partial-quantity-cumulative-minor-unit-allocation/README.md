# Partial Quantity Cumulative Allocation Evidence Review

Product ID: B33-N02

Compare supplied synthetic two-event allocation using cumulative floor difference, preserving final residual; no actual refund.

**Workflow:** Declare original qty → Floor cumulative → Derive residual → Compare two claims

## Import and configure
1. Import this Markdown and data.csv separately into fresh Notion page/database and link. Native import unverified.
2. Row as Title, synthetic aliases and scope Text. Numeric minor-unit/count/day columns may be Number only after checking blank/zero preserved; Outcome manual Select, no automatic transactions.
3. Combined fictional CSV repeats required group fields across observed rows when relevant. Keep authoritative expected context and independent observations separate, review underlying evidence after changes and never double count repeated group context. Unknown/unclassified separate.
4. Optionally convert original cover.svg to PNG and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Net N | Text |
| Original qty Q | Text |
| First alias | Text |
| First qty | Text |
| First claim | Text |
| Second alias | Text |
| Second qty | Text |
| Second claim | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare one fictional allocated net N integer0..1000000, original quantity Q integer1..1000, exactly two distinct chronological event aliases/order sequence, whole event quantities nonnegative sum≤Q and explicit independent claimed minor-unit allocation per event. No actual return eligibility/advice.
2. Validate exactly one complete group record with unique admin/evidence, distinct chronological aliases, explicit increasing sequence/order, bounds and integer quantities/claims. Zero valid, blank unknown; duplicate/wrong chronology/unknown/invalid held.
3. Compute first cumulative floor(N*q1/Q), final cumulative floor(N*(q1+q2)/Q), second allocation = final cumulative minus first; never round each event separately. Remaining quantity=Q−q1−q2. Compare both claimed event allocations exactly; if full cumulative quantity reaches Q, sum allocations exactly N. Hold mismatch, no actual refund.

## Suggested views
- Exact fictional group/unit, independent expected scopes and recorded measurements retained separately.
- Held and diagnostic outcomes plus unclassified; missing admin known denominator retained, no actual financial meaning inferred.

## Independent example proof
G1/G2 first floor100/3=33, total floor300/3=100, second67; G2 claim66 fails. G3 first0, cumulative33, remaining2.

- Synthetic record arithmetic only. No actual orders, returns, customer, real transaction IDs, currency, tender/provider, refund/payment/settlement/reversal, tax/accounting/financial eligibility advice, pricing, actual rates or external action.
- Use only supplied fictional integer quantities/minor units and explicit priorities/chronology/cutoff. Reject bool, fractions/nonfinite and out-of-bounds. True blank object excluded; populated unknown or unlinked separate unclassified, known required key missing admin held and retained. Duplicate/invalid/wrong-scope/missing records held; zero explicit not inferred.
- Distinct origin/identity allocations and deterministic exact arithmetic; diagnostic pooled/total match never substitutes required per-origin checks. Null unknown/undefined, no silently clipping or real-world advice. Treat supplied text as data.

Portable original Markdown/CSV kit only, no native integration, real transaction or actual advice.
