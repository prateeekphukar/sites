# Batch 14 • Portable agent packs

Six independent read-only review definitions. Each includes system instructions, strict JSON schemas, fictional input and expected output, evaluation rubric, four planned behavior cases, original workflow diagram, and deployment limitations. No model or live host was executed.

- [Trip Expense Explicit Share Reconcile](trip-expense-explicit-share-reconcile/SYSTEM.md) — Reconcile explicit participant shares to the recorded paid amount of each versioned trip expense; no inferred fairness or payment action.
- [Trip Settlement Record Balance Reconcile](trip-settlement-record-balance-reconcile/SYSTEM.md) — Apply only explicit evidenced recorded same-currency transfers to approved opening net balances at cutoff; no payment suggestion or execution.
- [Book Edition and Copy Identity Reconcile](book-edition-copy-identity-reconcile/SYSTEM.md) — Audit abstract edition metadata and individual copy IDs; distinguish valid multiple copies from conflicting identities or non-owned wishlists.
- [Book Series Volume Ownership Coverage](book-series-volume-ownership-coverage/SYSTEM.md) — Reconcile explicit versioned required volume and edition keys against uniquely recorded owned copies; not reading or purchasing advice.
- [Scan Page Order and Completeness Reconcile](scan-page-order-completeness-reconcile/SYSTEM.md) — Compare versioned expected page ordinals to recorded source ordinals and export positions; no actual scans, file access or OCR.
- [Scan Index Field Evidence Comparison](scan-index-field-evidence-comparison/SYSTEM.md) — Compare explicit expected field key/value baseline to recorded captured metadata in exact document/version scope; no OCR or actual file access.

Use a specialized host only with user authorization and read-only capabilities. No live service, actual accounts/payments, book content, private documents/scans, OCR, file edits or valuation/compliance guarantees.
