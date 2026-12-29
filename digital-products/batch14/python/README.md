# Peedeefff | Batch 14 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read supplied CSV only, JSON to stdout. No authentication, account, payment, media, actual scanned file, external data or external actions. All fixtures are invented aliases. These are evidence review tools, not financial advice, valuations, OCR or verification of real-world events. Use copied records; held rows require human review. A held result is not a completed reconciliation. Dates require an explicit timezone; cutoff is inclusive unless opening-transfer ordering requires strictly newer evidence. Headers exact names (additional columns ignored); UTF-8; IDs case-sensitive, all field edges trimmed. Quantities are integer minor units where relevant. Ratio strings rounded to six decimals; zero denominator null. Exit 2 means invalid input file/cutoff. Statuses are JSON; exit 0 does not imply all aligned. No automatic changes.

Run from this directory: `python -m unittest -v test_utilities.py`.

## Trip Expense Explicit Share Reconcile

Versioned expenses require an explicit semicolon-delimited participant roster including payer and exactly one share per roster alias. Zero shares valid; missing or extra participant held even if totals match. Net is paid minus explicit shares for aligned groups only; currencies separate, no FX/fairness/payment.

Input columns:

- `trip-expense-explicit-share-reconcile.expenses.csv`: `expense_id version payer currency paid_minor participants at evidence`

- `trip-expense-explicit-share-reconcile.shares.csv`: `expense_id version participant currency share_minor at evidence`

Example: `python trip_expense_explicit_share_reconcile.py samples/trip-expense-explicit-share-reconcile.expenses.csv samples/trip-expense-explicit-share-reconcile.shares.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/trip-expense-explicit-share-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/trip-expense-explicit-share-reconcile.svg).

## Trip Settlement Record Balance Reconcile

Opening roster approved at a common snapshot with zero total in one currency; transfers strictly after opening and by cutoff; payer plus / payee minus. No financial advice or actual/suggested transfers.

Input columns:

- `trip-settlement-record-balance-reconcile.opening.csv`: `participant currency opening_minor approved snapshot_at evidence`

- `trip-settlement-record-balance-reconcile.transfers.csv`: `transfer_id payer payee currency minor at evidence`

Example: `python trip_settlement_record_balance_reconcile.py samples/trip-settlement-record-balance-reconcile.opening.csv samples/trip-settlement-record-balance-reconcile.transfers.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/trip-settlement-record-balance-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/trip-settlement-record-balance-reconcile.svg).

## Book Edition Copy Identity Reconcile

Optional ISBN strips spaces/hyphens and validates checksum only; no external lookup. Distinct copy IDs can be multiple owned copies of same edition. Wishlist and borrowed are recorded but not owned.

Input columns:

- `book-edition-copy-identity-reconcile.editions.csv`: `edition_id work binding language isbn revision snapshot_at evidence`

- `book-edition-copy-identity-reconcile.copies.csv`: `copy_id edition_id work binding language isbn revision state at evidence`

Example: `python book_edition_copy_identity_reconcile.py samples/book-edition-copy-identity-reconcile.editions.csv samples/book-edition-copy-identity-reconcile.copies.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/book-edition-copy-identity-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/book-edition-copy-identity-reconcile.svg).

## Book Series Volume Ownership Coverage

One volume key per series, one declared version per series; duplicate copy alias anywhere holds involved volumes. Only exact owned edition/version counts once. Optional excluded, denominator zero null.

Input columns:

- `book-series-volume-ownership-coverage.volumes.csv`: `series version volume edition required snapshot_at evidence`

- `book-series-volume-ownership-coverage.copies.csv`: `copy_id series version volume edition state at evidence`

Example: `python book_series_volume_ownership_coverage.py samples/book-series-volume-ownership-coverage.volumes.csv samples/book-series-volume-ownership-coverage.copies.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/book-series-volume-ownership-coverage.expected.json`. Workflow diagram: [SVG](diagrams/book-series-volume-ownership-coverage.svg).

## Scan Page Order Completeness Reconcile

Compare explicit metadata page ordinals and exported positions 1..N; bounded expected count 100000. Missing/extra pages and reorder held. No actual file reading or OCR.

Input columns:

- `scan-page-order-completeness-reconcile.documents.csv`: `document revision expected_pages snapshot_at evidence`

- `scan-page-order-completeness-reconcile.pages.csv`: `document revision source_ordinal exported_position captured_at evidence`

Example: `python scan_page_order_completeness_reconcile.py samples/scan-page-order-completeness-reconcile.documents.csv samples/scan-page-order-completeness-reconcile.pages.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/scan-page-order-completeness-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/scan-page-order-completeness-reconcile.svg).

## Scan Index Field Evidence Comparison

Exact value comparison including explicit known empty; unknown is held. Known required field key with missing administrative baseline ID stays in denominator. Values use surrounding whitespace trim (no case folding or fuzzy comparison).

Input columns:

- `scan-index-field-evidence-comparison.baseline.csv`: `document revision field required expected_value baseline_id snapshot_at evidence`

- `scan-index-field-evidence-comparison.captures.csv`: `document revision field captured_value capture_state capture_id captured_at evidence`

Example: `python scan_index_field_evidence_comparison.py samples/scan-index-field-evidence-comparison.baseline.csv samples/scan-index-field-evidence-comparison.captures.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/scan-index-field-evidence-comparison.expected.json`. Workflow diagram: [SVG](diagrams/scan-index-field-evidence-comparison.svg).
