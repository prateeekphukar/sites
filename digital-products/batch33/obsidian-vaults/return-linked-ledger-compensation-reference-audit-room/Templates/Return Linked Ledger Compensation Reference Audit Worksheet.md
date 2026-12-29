---
kit_id: "return-linked-ledger-compensation-reference-audit-room"
status: draft
review_date:
---
# Return Linked Ledger Compensation Reference Audit Worksheet

> [!info] Audit one fictional compensation reference against two exact original settled aliases.

## Explicit fictional inputs
- scope_alias:
- unit_alias:
- settled:
- compensation:

## Review fields
- settled_results:
- combined_net:
- claimed_combined_net:
- claims_match:

## Verification gate
- [ ] Exactly two distinct fictional settled aliases, same declared synthetic scope/unit, positive whole amount1..1e6, explicit unique positive sequence (schema bounded1..1e6), claimed net nonnegative whole. One distinct compensation alias, exact same scope/unit, sequence strictly greater than both, positive amount≤linked original amount and explicit linked_original one of settled aliases. No provider reversal or actual financial records, eligibility/accounting advice. Invalid/missing/duplicate scope or amount blocked.
- [ ] Map compensation exclusively by linked original alias; subtract amount only there. Other settled amount unchanged. Compare claimed net for each original (expected−claimed), compute combined net and sum claimed. Equal combined totals insufficient if attribution wrong. No silent transfer or netting across unlinked aliases.
- [ ] Claims match requires both exact per-original net values; report combined diagnostics independent. This is fictional arithmetic, never execute refund/reversal/payment or legal/accounting action.

## Counterexamples
- 100/60 comp40 linked S2: Expected100/20 total120; claim60/60 has correct total but wrong linkage.
- Claim100/20: Both exact.
- Compensation larger than linked original or sequence not later: Blocked, no clipping.
- Unknown link or duplicate alias/scope mismatch: Invalid, no invented reference.

## Links
- [[Templates/Return Split Tender Origin Cap Audit Worksheet|Return Split Tender Origin Cap Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
