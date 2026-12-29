# Peedeefff | Batch 33 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic fictional minor-unit and quantity arithmetic only. No real refunds, tender/provider access, customer data, payments, tax, eligibility, accounting or financial advice, actual commerce actions. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded minor-unit and quantity fields; explicit zero accepted where nonnegative, never inferred. Signed derived cash and adjusted amounts; null basis-point rate for zero denominator.  Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Return Order Discount Largest Remainder Audit

Three distinct synthetic lines, explicit priority permutation. Exact integer largest remainder (floor then distribute leftovers descending remainder/ascending priority). Compare per-line allocation not merely sum; no tax or refund advice.

Input CSV columns:

- return-order-discount-largest-remainder-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit discount

- return-order-discount-largest-remainder-audit.records.csv: scope version record_id admin observed_at evidence unit line gross priority claimed_discount

Example: python return_order_discount_largest_remainder_audit.py samples/return-order-discount-largest-remainder-audit.authorities.csv samples/return-order-discount-largest-remainder-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/return-order-discount-largest-remainder-audit.expected.json. Workflow diagram: diagrams/return-order-discount-largest-remainder-audit.svg.

## Return Partial Quantity Cumulative Minor Unit Allocation

Two chronological events by unique sequence with nondecreasing recorded timestamp. Cumulative exact floor and subtract prior cumulative allocation so final full quantity preserves units, not per-event independent rounding. No actual refund.

Input CSV columns:

- return-partial-quantity-cumulative-minor-unit-allocation.authorities.csv: scope version expected complete admin from_at observed_at evidence unit net_value original_qty

- return-partial-quantity-cumulative-minor-unit-allocation.records.csv: scope version record_id admin observed_at evidence unit sequence returned_qty claimed_amount

Example: python return_partial_quantity_cumulative_minor_unit_allocation.py samples/return-partial-quantity-cumulative-minor-unit-allocation.authorities.csv samples/return-partial-quantity-cumulative-minor-unit-allocation.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/return-partial-quantity-cumulative-minor-unit-allocation.expected.json. Workflow diagram: diagrams/return-partial-quantity-cumulative-minor-unit-allocation.svg.

## Return Split Tender Origin Cap Audit

Exactly two fictional tender aliases. Prior settled reduces per-origin capture cap; pool diagnostic only, no reallocation or actual tender/payment interaction.

Input CSV columns:

- return-split-tender-origin-cap-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- return-split-tender-origin-cap-audit.records.csv: scope version record_id admin observed_at evidence unit tender capture prior_settled later_recorded

Example: python return_split_tender_origin_cap_audit.py samples/return-split-tender-origin-cap-audit.authorities.csv samples/return-split-tender-origin-cap-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/return-split-tender-origin-cap-audit.expected.json. Workflow diagram: diagrams/return-split-tender-origin-cap-audit.svg.

## Return Linked Ledger Compensation Reference Audit

Two positive settled records and one distinct later compensation referencing one exact alias, same scope/version/unit. Compare each linked net and total. Not an actual reversal or provider integration.

Input CSV columns:

- return-linked-ledger-compensation-reference-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit claimed_total

- return-linked-ledger-compensation-reference-audit.records.csv: scope version record_id admin observed_at evidence unit sequence entry_alias state amount linked_alias claimed_net

Example: python return_linked_ledger_compensation_reference_audit.py samples/return-linked-ledger-compensation-reference-audit.authorities.csv samples/return-linked-ledger-compensation-reference-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/return-linked-ledger-compensation-reference-audit.expected.json. Workflow diagram: diagrams/return-linked-ledger-compensation-reference-audit.svg.

## Return Original Sale Cohort Unit Rate Reconcile

Three unique fictional original-order aliases with one explicit independent linked observation each. Half-open sale cohort, return cutoff inclusive; outside-cohort and cohort after cutoff distinct. Zero denominator yields null and requires blank rate claim. No actual commerce analytics.

Input CSV columns:

- return-original-sale-cohort-unit-rate-reconcile.authorities.csv: scope version expected complete admin from_at observed_at evidence start end cutoff_day claimed_sold claimed_returned claimed_rate_bps

- return-original-sale-cohort-unit-rate-reconcile.records.csv: scope version record_id admin observed_at evidence order_alias sale_day sold_qty return_day returned_qty return_receipt

Example: python return_original_sale_cohort_unit_rate_reconcile.py samples/return-original-sale-cohort-unit-rate-reconcile.authorities.csv samples/return-original-sale-cohort-unit-rate-reconcile.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/return-original-sale-cohort-unit-rate-reconcile.expected.json. Workflow diagram: diagrams/return-original-sale-cohort-unit-rate-reconcile.svg.

## Return Cash Versus Noncash Recovery Reconcile

Explicit nonnegative minor-unit components and signed results. Cash credit reduces cash; noncash recovery reduces hypothetical adjusted calculation only. Compare separate claims; not accounting advice or actual payments.

Input CSV columns:

- return-cash-versus-noncash-recovery-reconcile.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- return-cash-versus-noncash-recovery-reconcile.records.csv: scope version record_id admin observed_at evidence unit refund freight processing received_cash_credit noncash_recovery claimed_cash claimed_adjusted

Example: python return_cash_versus_noncash_recovery_reconcile.py samples/return-cash-versus-noncash-recovery-reconcile.authorities.csv samples/return-cash-versus-noncash-recovery-reconcile.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/return-cash-versus-noncash-recovery-reconcile.expected.json. Workflow diagram: diagrams/return-cash-versus-noncash-recovery-reconcile.svg.
