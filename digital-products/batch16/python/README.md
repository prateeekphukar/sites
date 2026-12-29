# Peedeefff | Batch 16 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read supplied CSV only, JSON to stdout. No authentication, accounts, payments, actual manuals, external data or external actions. All fixtures are invented aliases. These are evidence review tools, not repair advice, financial or tax advice, valuations, compliance or verification of real-world events. Use copied records; held rows require human review. A held result is not a completed reconciliation. Evidence timestamps and cutoff require explicit timezone; cutoff is inclusive. Bill-period dates are strict ISO calendar dates with half-open bounds; cutoff date interpreted in UTC. All-whitespace input rows are ignored; populated missing keys are held. Headers exact names (additional columns ignored); UTF-8; IDs case-sensitive, all field edges trimmed. Quantities are distinct integer count units or integer minor currency units where declared. Ratio strings rounded to six decimals; zero denominator null. Exit 2 means invalid input file/cutoff. Statuses are JSON; exit 0 does not imply all aligned. No automatic changes.

Run from this directory: `python -m unittest -v test_utilities.py`.

## Household Part Reference Evidence Match

Exact aliases from a manually supplied benign organizer/stationery reference only. Unknown/not-listed or invalid reference is not approved; no compatibility or repair certification, fuzzy match, shopping or actual manual lookup.

Input columns:

- `household-part-reference-evidence-match.allowed.csv`: `item model reference_version part rule_id snapshot_at evidence`

- `household-part-reference-evidence-match.proposals.csv`: `proposal_id item model reference_version part proposed_at evidence`

Example: `python household_part_reference_evidence_match.py samples/household-part-reference-evidence-match.allowed.csv samples/household-part-reference-evidence-match.proposals.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/household-part-reference-evidence-match.expected.json`. Workflow diagram: [SVG](diagrams/household-part-reference-evidence-match.svg).

## Household Service Visit Task Record Reconcile

Benign organizer/inventory/manual filing task metadata only. Required known logical visit-task remains denominator if administrative alias missing. Documented completion not verification of safety/fit or actual work. No provider contacts or repair instructions.

Input columns:

- `household-service-visit-task-record-reconcile.required.csv`: `visit task item version required baseline_id snapshot_at evidence`

- `household-service-visit-task-record-reconcile.observations.csv`: `visit task item version observation_id status observed_at evidence`

Example: `python household_service_visit_task_record_reconcile.py samples/household-service-visit-task-record-reconcile.required.csv samples/household-service-visit-task-record-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/household-service-visit-task-record-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/household-service-visit-task-record-reconcile.svg).

## In Kind Offer Receipt Quantity Reconcile

Noncash goods handoff records, per versioned offer line and count unit. Accepted receipt quantity positive integer; pending never counted, unknown accepted or overage held. Residual is only recorded-evidence remainder; not proof of actual outstanding goods. No pledges, valuation, money or donor records.

Input columns:

- `in-kind-offer-receipt-quantity-reconcile.offers.csv`: `offer line item version unit offered_qty approved offer_id snapshot_at evidence`

- `in-kind-offer-receipt-quantity-reconcile.receipts.csv`: `offer line item version unit received_qty status receipt_id observed_at evidence`

Example: `python in_kind_offer_receipt_quantity_reconcile.py samples/in-kind-offer-receipt-quantity-reconcile.offers.csv samples/in-kind-offer-receipt-quantity-reconcile.receipts.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/in-kind-offer-receipt-quantity-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/in-kind-offer-receipt-quantity-reconcile.svg).

## In Kind Purpose Disposition Evidence Reconcile

Explicit purpose aliases and eligible destination roster, noncash count units. A handoff may have separate assigned, sent and received records, exact same quantity/destination; only one confirmed receipt stage per handoff counts. Conflict, confirmed-receipt overdraw and invalid destinations held; pending handoffs are shown but never counted as confirmed. No actual disposition, donor/beneficiary records, tax or legal interpretation.

Input columns:

- `in-kind-purpose-disposition-evidence-reconcile.lots.csv`: `lot item version unit purpose destinations approved_qty approval_id approved snapshot_at evidence`

- `in-kind-purpose-disposition-evidence-reconcile.events.csv`: `lot item version unit purpose destination handoff_id event_id stage quantity observed_at evidence`

Example: `python in_kind_purpose_disposition_evidence_reconcile.py samples/in-kind-purpose-disposition-evidence-reconcile.lots.csv samples/in-kind-purpose-disposition-evidence-reconcile.events.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/in-kind-purpose-disposition-evidence-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/in-kind-purpose-disposition-evidence-reconcile.svg).

## Utility Bill Period Coverage Audit

Date-only half-open billing windows using actual calendar days, end no later than UTC cutoff date. Independent evidence records exact service/cycle/version/unit; sweep events report zero-depth gaps and depth>1 overlap segments, adjacency valid. Union count does not assert consumption or tariff. No billing advice/payment.

Input columns:

- `utility-bill-period-coverage-audit.windows.csv`: `service cycle version unit start end window_id snapshot_at evidence`

- `utility-bill-period-coverage-audit.bills.csv`: `service cycle version unit start end bill_id observed_at evidence`

Example: `python utility_bill_period_coverage_audit.py samples/utility-bill-period-coverage-audit.windows.csv samples/utility-bill-period-coverage-audit.bills.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/utility-bill-period-coverage-audit.expected.json`. Workflow diagram: [SVG](diagrams/utility-bill-period-coverage-audit.svg).

## Utility Bill Line Total Evidence Reconcile

Authoritative statement total in one declared currency and required line inventory. Currency code syntax is three uppercase letters and exact declared-code equality; no official currency catalog lookup. Signed integer minor units, exact category/key/version/currency; verified explicit zero valid, absent/duplicate/unknown/invalid line held. Only complete set permits component sum and signed difference; no aggregation across currencies, billing advice, tariffs, taxes or payments.

Input columns:

- `utility-bill-line-total-evidence-reconcile.statements.csv`: `statement version currency total_minor statement_admin snapshot_at evidence`

- `utility-bill-line-total-evidence-reconcile.expected.csv`: `statement version currency line_key category required line_admin snapshot_at evidence`

- `utility-bill-line-total-evidence-reconcile.lines.csv`: `statement version currency line_key category amount_minor line_id observed_at evidence`

Example: `python utility_bill_line_total_evidence_reconcile.py samples/utility-bill-line-total-evidence-reconcile.statements.csv samples/utility-bill-line-total-evidence-reconcile.expected.csv samples/utility-bill-line-total-evidence-reconcile.lines.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/utility-bill-line-total-evidence-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/utility-bill-line-total-evidence-reconcile.svg).
