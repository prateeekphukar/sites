---
kit_id: "return-linked-ledger-compensation-reference-audit-room"
status: draft
review_date:
---
# Return Split Tender Origin Cap Audit Worksheet

> [!info] Compare synthetic independent tender-origin remaining amounts to later recorded allocations.

## Explicit fictional inputs
- scope_alias:
- tenders:

## Review fields
- tenders:
- pooled_remaining:
- pooled_later:
- pooled_headroom:
- per_tender_gate:
- pooled_gate:

## Verification gate
- [ ] Exactly two distinct synthetic tender aliases, same invented scope/minor unit; whole capture/prior settled/later-recorded0..1e6. Prior≤capture, explicit zero distinct blank; duplicate/missing/negative invalid. No real tender/payment details, refund eligibility, provider operations, accounting/tax advice.
- [ ] Per tender remaining=capture−prior settled; excess=max(0,later recorded−remaining). Per-tender gate every later≤its origin remaining; no moving excess across tenders. Pooled remaining and pooled later sums, pooled headroom=remaining−later, pooled gate diagnostic only.
- [ ] Return each remaining/excess, pooled diagnostic, hold if any origin exceeds even pooled gate passes. Never select payment method, eligibility or actual refund actions.

## Counterexamples
- Capture60/40, prior50/0, later20/10: Remaining10/40, excess10/0, pooled later30≤50 but per tender holds.
- Later10/20: Both exact within per-origin caps.
- Prior>capture or negative: Blocked, no clipping.
- Duplicate or missing tender alias/amount: Invalid, no inferred credit.

## Links
- [[Templates/Return Linked Ledger Compensation Reference Audit Worksheet|Return Linked Ledger Compensation Reference Audit Worksheet]]
- [[Templates/Evidence Exceptions|Evidence Exceptions]]
- [[Templates/Scope and Review Summary|Scope and Review Summary]]
- [[Home]]
