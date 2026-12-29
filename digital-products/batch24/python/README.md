# Peedeefff | Batch 24 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Fabricated aliases only. No real addresses, vendors, patrons, books content, credentials, actual purchases/orders/renewals/checkouts/payments, finance/construction advice, floor plans, safety advice or external access. Decorative finish samples only, nonstructural record metadata. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. Local calendar dates explicitly supplied; no inferred timezone. IDs case-sensitive after surrounding whitespace trim; wholly blank rows ignored, populated missing logical key held. Known required key missing admin remains denominator. Explicit zero is not blank. Whole numeric fields 0..1,000,000,000 unless positive required; quantity decimals up to six places and amount decimals up to two places. Ratios strings six decimal places, zero denominator null. Invalid CSV structure/cutoff returns exit 2, held statuses JSON exit 0; no success certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Renovation Room Finish Selection Order Reconcile

Fictional nonstructural decorative finish/color sample aliases only. Count is whole; other explicit declared unit can be nonnegative decimal up to six places, compared only exact same unit. Confirmed requires observed quantity including explicit zero; not_ordered/canceled are recorded states, quantity may be absent and never match as confirmed. No actual product, dimensions, installation, safety, structural work, purchasing or recommendations.

Input CSV columns:

- renovation-room-finish-selection-order-reconcile.required.csv: project room revision sample_id finish_alias unit ordered_qty required baseline_admin evidence_from snapshot_at evidence

- renovation-room-finish-selection-order-reconcile.observations.csv: project room revision sample_id finish_alias unit observed_qty state observation_id observed_at evidence

Example: python renovation_room_finish_selection_order_reconcile.py samples/renovation-room-finish-selection-order-reconcile.required.csv samples/renovation-room-finish-selection-order-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/renovation-room-finish-selection-order-reconcile.expected.json. Workflow diagram: diagrams/renovation-room-finish-selection-order-reconcile.svg.

## Renovation Room Finish Allowance Reconcile

Fictional nonstructural decorative finish allowance metadata. Explicit same declared currency alias, exact nonnegative two-decimal amount converted to integer cents, zero is valid. Complete room totals only with affirmed full inventory, declared line count and every required exact line. Signed chosen minus allowance, not recommendation or approval to purchase. No real quotes, construction, product, finance, tax or accounting advice and no FX.

Input CSV columns:

- renovation-room-finish-allowance-reconcile.rooms.csv: project room revision currency complete_inventory expected_line_count room_admin evidence_from snapshot_at evidence

- renovation-room-finish-allowance-reconcile.required.csv: project room revision currency line_key allowance_amount line_admin snapshot_at evidence

- renovation-room-finish-allowance-reconcile.observations.csv: project room revision currency line_key chosen_amount observation_id observed_at evidence

Example: python renovation_room_finish_allowance_reconcile.py samples/renovation-room-finish-allowance-reconcile.rooms.csv samples/renovation-room-finish-allowance-reconcile.required.csv samples/renovation-room-finish-allowance-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/renovation-room-finish-allowance-reconcile.expected.json. Workflow diagram: diagrams/renovation-room-finish-allowance-reconcile.svg.

## Craft Market Booth Session Assignment Audit

Synthetic event/layout/session/slot and planned vendor aliases, fixed capacity exactly one. Observation alias identifies the planned vendor even for explicit unassigned/withdrawn state, neither counts occupied. Expected and observed assigned vendor aliases exclusive within same event/session, separate sessions independent. No map, physical site, crowd safety or actual assignments, communications, payments or vendor decisions.

Input CSV columns:

- craft-market-booth-session-assignment-audit.required.csv: event layout_revision session slot vendor_alias slot_capacity slot_admin evidence_from snapshot_at evidence

- craft-market-booth-session-assignment-audit.observations.csv: event layout_revision session slot vendor_alias state observation_id observed_at evidence

Example: python craft_market_booth_session_assignment_audit.py samples/craft-market-booth-session-assignment-audit.required.csv samples/craft-market-booth-session-assignment-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/craft-market-booth-session-assignment-audit.expected.json. Workflow diagram: diagrams/craft-market-booth-session-assignment-audit.svg.

## Craft Market Stock Carryback Reconcile

Synthetic event/SKU inventory records only, whole opening brought/restock/carryback and distinct disposition counts, user-declared complete log and no-event affirmation. Excess dispositions held, not a negative inventory forecast. Explicit zero vs blank. Category sold is a record label, not actual sales, prices, tax, payment or forecasting advice.

Input CSV columns:

- craft-market-stock-carryback-reconcile.stock.csv: event revision sku opening_brought restock closing_carryback complete_log no_dispositions_affirmed stock_admin evidence_from snapshot_at evidence

- craft-market-stock-carryback-reconcile.dispositions.csv: event revision sku disposition_id category count observation_id observed_at evidence

Example: python craft_market_stock_carryback_reconcile.py samples/craft-market-stock-carryback-reconcile.stock.csv samples/craft-market-stock-carryback-reconcile.dispositions.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/craft-market-stock-carryback-reconcile.expected.json. Workflow diagram: diagrams/craft-market-stock-carryback-reconcile.svg.

## Library Physical Copy Loan Interval Audit

Synthetic physical copy loan records, explicit user-declared local cutoff date, no timezone inference. Returned interval [checkout,return); active [checkout,cutoff+1 day). Same-day returned is explicit zero-day span at date resolution, not proof of no actual custody. Adjacent valid, future/reversed/overlap/duplicate held even known interval with missing admin. No patron data, books text, lending policy/fines, actual checkout or access.

Input CSV columns:

- library-physical-copy-loan-interval-audit.copies.csv: library copy_alias revision cutoff_date copy_admin snapshot_at evidence

- library-physical-copy-loan-interval-audit.loans.csv: library copy_alias revision loan_id checkout_date return_date state loan_admin recorded_at evidence

Example: python library_physical_copy_loan_interval_audit.py samples/library-physical-copy-loan-interval-audit.copies.csv samples/library-physical-copy-loan-interval-audit.loans.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/library-physical-copy-loan-interval-audit.expected.json. Workflow diagram: diagrams/library-physical-copy-loan-interval-audit.svg.

## Library Renewal Due Date Chain Audit

Fictional local-calendar due-date record chain. Complete explicit ordered attempt inventory, unique evidence and strict increasing observed timestamp, exact prior due date; approved new date strictly later, denied/pending blank new date preserves prior. No attempts only if explicitly affirmed. Compare final date only complete; no real borrower/book, invented policy, fines, actual renewal/reminders or recommendations.

Input CSV columns:

- library-renewal-due-date-chain-audit.loans.csv: library copy_alias loan_id revision opening_due reported_final_due complete_chain no_renewals_affirmed loan_admin evidence_from snapshot_at evidence

- library-renewal-due-date-chain-audit.required.csv: library copy_alias loan_id revision attempt_id position attempt_admin snapshot_at evidence

- library-renewal-due-date-chain-audit.observations.csv: library copy_alias loan_id revision attempt_id state prior_due new_due observation_id observed_at evidence

Example: python library_renewal_due_date_chain_audit.py samples/library-renewal-due-date-chain-audit.loans.csv samples/library-renewal-due-date-chain-audit.required.csv samples/library-renewal-due-date-chain-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/library-renewal-due-date-chain-audit.expected.json. Workflow diagram: diagrams/library-renewal-due-date-chain-audit.svg.

Local QA: eight unittest methods passed, six exact actual CLI fixtures, 12 malformed-input/cutoff cases and 47 targeted actual CLI mutations.
