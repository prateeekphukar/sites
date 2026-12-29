# Peedeefff | Batch 15 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read supplied CSV only, JSON to stdout. No authentication, real account, seating assignment, grading, actual contact, external data or external actions. All fixtures are invented aliases. These are evidence review tools, not grading, food advice, software licensing compliance or verification of real-world events. Use copied records; held rows require human review. A held result is not a completed reconciliation. Dates require an explicit timezone; cutoff is inclusive unless opening-transfer ordering requires strictly newer evidence. Headers exact names (additional columns ignored); UTF-8; IDs case-sensitive, all field edges trimmed. Quantities are integer counts. Ratio strings rounded to six decimals; zero denominator null. Exit 2 means invalid input file/cutoff. Statuses are JSON; exit 0 does not imply all aligned. No automatic changes.

Run from this directory: `python -m unittest -v test_utilities.py`.

## Event Seating Pair Constraint Audit

Unordered pair keys; same-table together vs different-table apart. Exact assignment snapshot, intentional nonattending with no table or seat is not a valid pair target. Duplicate pair or seat alias, inconsistent versions and unknown participants held. No seating assignment generation or real guest records.

Input columns:

- `event-seating-pair-constraint-audit.seating.csv`: `event revision guest attending table seat_id assignment_id snapshot_at evidence`

- `event-seating-pair-constraint-audit.constraints.csv`: `event revision guest_a guest_b relation constraint_id at evidence`

Example: `python event_seating_pair_constraint_audit.py samples/event-seating-pair-constraint-audit.seating.csv samples/event-seating-pair-constraint-audit.constraints.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/event-seating-pair-constraint-audit.expected.json`. Workflow diagram: [SVG](diagrams/event-seating-pair-constraint-audit.svg).

## Event Confirmed Meal Count Reconcile

Compare confirmed guest meal codes to explicit count sheet, unknown guests suppress variance for affected event. Confirmed explicit none consumes no meal; pending meal choice holds; unknown event count cannot be considered definitive. Known zero valid. No menu, diet, medical, safety or catering advice/actions.

Input columns:

- `event-confirmed-meal-count-reconcile.guests.csv`: `event revision guest rsvp meal_code confirmation_id at evidence`

- `event-confirmed-meal-count-reconcile.tally.csv`: `event revision meal_code recorded_count tally_id snapshot_at evidence`

Example: `python event_confirmed_meal_count_reconcile.py samples/event-confirmed-meal-count-reconcile.guests.csv samples/event-confirmed-meal-count-reconcile.tally.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/event-confirmed-meal-count-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/event-confirmed-meal-count-reconcile.svg).

## Peer Review Pair Allocation Coverage

Directed review graph, exact quotas by eligible participant; group exclusion explicitly declared for scope. Valid pairs count; over/under shown, coverage capped by quota and zero denominator null. Missing admin alias known quota retained. No actual allocation or grades. Quota coverage is capped per person and cannot conceal over-assignment in the status column.

Input columns:

- `peer-review-pair-allocation-coverage.roster.csv`: `project round revision person group eligible required_in required_out exclude_same_group roster_id snapshot_at evidence`

- `peer-review-pair-allocation-coverage.pairs.csv`: `project round revision reviewer author pair_id at evidence`

Example: `python peer_review_pair_allocation_coverage.py samples/peer-review-pair-allocation-coverage.roster.csv samples/peer-review-pair-allocation-coverage.pairs.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/peer-review-pair-allocation-coverage.expected.json`. Workflow diagram: [SVG](diagrams/peer-review-pair-allocation-coverage.svg).

## Peer Review Assignment Submission Reconcile

Exact approved pair key, reviewer and author aliases, draft revision, round, evidence and cutoff. Known required pair with missing admin ID remains denominator; receipt after due held. No grades or feedback content.

Input columns:

- `peer-review-assignment-submission-reconcile.required.csv`: `project round pair_key reviewer author draft_revision required due_at baseline_id snapshot_at evidence`

- `peer-review-assignment-submission-reconcile.receipts.csv`: `project round pair_key reviewer author draft_revision receipt_id outcome received_at evidence`

Example: `python peer_review_assignment_submission_reconcile.py samples/peer-review-assignment-submission-reconcile.required.csv samples/peer-review-assignment-submission-reconcile.receipts.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/peer-review-assignment-submission-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/peer-review-assignment-submission-reconcile.svg).

## Software Named Seat Entitlement Audit

Manual fixed named-seat model only. Per workspace and plan explicit nonnegative allowance, active consumes, inactive not consumed, pending held. No free seat assertion when held assignments remain; no billing/vendor compliance or account operations.

Input columns:

- `software-named-seat-entitlement-audit.plans.csv`: `workspace plan version allowance entitlement_id approved snapshot_at evidence`

- `software-named-seat-entitlement-audit.seats.csv`: `workspace plan version seat user state assignment_id observed_at evidence`

Example: `python software_named_seat_entitlement_audit.py samples/software-named-seat-entitlement-audit.plans.csv samples/software-named-seat-entitlement-audit.seats.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/software-named-seat-entitlement-audit.expected.json`. Workflow diagram: [SVG](diagrams/software-named-seat-entitlement-audit.svg).

## Software Seat Release Evidence Reconcile

Manual approved release requirement, exact named seat/user/plan/version, inclusive earliest-through-due evidence window clipped at cutoff. Duplicate observations hold, active/pending not completed. No actual account access/revocation.

Input columns:

- `software-seat-release-evidence-reconcile.required.csv`: `workspace plan version seat user required earliest_at due_at requirement_id approved snapshot_at evidence`

- `software-seat-release-evidence-reconcile.observations.csv`: `workspace plan version seat user observation_id state observed_at evidence`

Example: `python software_seat_release_evidence_reconcile.py samples/software-seat-release-evidence-reconcile.required.csv samples/software-seat-release-evidence-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/software-seat-release-evidence-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/software-seat-release-evidence-reconcile.svg).
