# Peedeefff | Batch 42 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic small repair-counter administrative record QA only; no technical repair, diagnostics, real customer or serial data, compatibility, actual approval, stock action, legal or warranty decisions, or external action. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer counts and elapsed minutes; explicit aliases and exact revision/evidence. Held structural errors blank results; valid reconciliation mismatches retain derived arithmetic. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Repair Accessory Custody Partition Audit

Three distinct synthetic accessory records; partition per alias with explicit retained evidence when positive. Excess and unaccounted separate, never offset one another. No actual custody action, repair or customer records.

Input CSV columns:

- repair-accessory-custody-partition-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- repair-accessory-custody-partition-audit.records.csv: scope version record_id admin observed_at evidence unit accessory intake returned retained outstanding retention_receipt

Example: python repair_accessory_custody_partition_audit.py samples/repair-accessory-custody-partition-audit.authorities.csv samples/repair-accessory-custody-partition-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/repair-accessory-custody-partition-audit.expected.json. Workflow diagram: diagrams/repair-accessory-custody-partition-audit.svg.

## Repair Revised Estimate Line Decision Crosswalk

Three distinct prior lines and three distinct current lines by revision, compare exact aliases and fingerprints regardless of row order. Missing prior unmatched, changed fingerprint takes precedence over prior decision, same fingerprint nonaccepted separate. No current approval inferred even aligned. No actual estimates, prices, legal/warranty decisions.

Input CSV columns:

- repair-revised-estimate-line-decision-crosswalk.authorities.csv: scope version expected complete admin from_at observed_at evidence unit prior_revision current_revision

- repair-revised-estimate-line-decision-crosswalk.records.csv: scope version record_id admin observed_at evidence unit row_kind revision line fingerprint decision

Example: python repair_revised_estimate_line_decision_crosswalk.py samples/repair-revised-estimate-line-decision-crosswalk.authorities.csv samples/repair-revised-estimate-line-decision-crosswalk.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/repair-revised-estimate-line-decision-crosswalk.expected.json. Workflow diagram: diagrams/repair-revised-estimate-line-decision-crosswalk.svg.

## Repair Two Receipt Hold Release Closure

Two distinct synthetic receipt partition records; release no more than own held quantity, receipt gross plus cancellation bounded by order, outstanding subtracts gross not accepted only. No stock/ordering action or actual customer.

Input CSV columns:

- repair-two-receipt-hold-release-closure.authorities.csv: scope version expected complete admin from_at observed_at evidence unit order_qty cancelled

- repair-two-receipt-hold-release-closure.records.csv: scope version record_id admin observed_at evidence unit receipt gross accepted held rejected released

Example: python repair_two_receipt_hold_release_closure.py samples/repair-two-receipt-hold-release-closure.authorities.csv samples/repair-two-receipt-hold-release-closure.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/repair-two-receipt-hold-release-closure.expected.json. Workflow diagram: diagrams/repair-two-receipt-hold-release-closure.svg.

## Repair Two Ticket Reservation Release Closure

Two distinct synthetic ticket reservation records. Issue and release separately subtract from reserved, total reservation bounded by opening, only issuance reduces on-hand. No actual stock or ticket changes.

Input CSV columns:

- repair-two-ticket-reservation-release-closure.authorities.csv: scope version expected complete admin from_at observed_at evidence unit opening

- repair-two-ticket-reservation-release-closure.records.csv: scope version record_id admin observed_at evidence unit ticket reserved issued released

Example: python repair_two_ticket_reservation_release_closure.py samples/repair-two-ticket-reservation-release-closure.authorities.csv samples/repair-two-ticket-reservation-release-closure.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/repair-two-ticket-reservation-release-closure.expected.json. Workflow diagram: diagrams/repair-two-ticket-reservation-release-closure.svg.

## Repair Replacement Serial Alias Lineage Audit

Synthetic alias chain only, three declared distinct aliases, two independently evidenced directed edges, disjoint endpoints except exact middle. Compare ordered chain and terminal claim. No real serials, compatibility, repair or warranty determination.

Input CSV columns:

- repair-replacement-serial-alias-lineage-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit initial_alias middle_alias terminal_alias claimed_terminal

- repair-replacement-serial-alias-lineage-audit.records.csv: scope version record_id admin observed_at evidence unit predecessor successor sequence

Example: python repair_replacement_serial_alias_lineage_audit.py samples/repair-replacement-serial-alias-lineage-audit.authorities.csv samples/repair-replacement-serial-alias-lineage-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/repair-replacement-serial-alias-lineage-audit.expected.json. Workflow diagram: diagrams/repair-replacement-serial-alias-lineage-audit.svg.

## Repair Two Wait Reason Exclusive Clock Audit

Two synthetic independently evidenced half-open wait intervals within positive abstract elapsed-minute horizon. Count approval only, parts only, both, neither; union and complete partition (zero interval permitted). No real tracking, repair, approval or technical diagnosis.

Input CSV columns:

- repair-two-wait-reason-exclusive-clock-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit horizon

- repair-two-wait-reason-exclusive-clock-audit.records.csv: scope version record_id admin observed_at evidence unit reason start end

Example: python repair_two_wait_reason_exclusive_clock_audit.py samples/repair-two-wait-reason-exclusive-clock-audit.authorities.csv samples/repair-two-wait-reason-exclusive-clock-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/repair-two-wait-reason-exclusive-clock-audit.expected.json. Workflow diagram: diagrams/repair-two-wait-reason-exclusive-clock-audit.svg.
