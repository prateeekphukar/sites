# Peedeefff | Batch 41 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic review-record arithmetic only; no actual study scheduling, intervals advice, grades, predictions, student info, notifications, or external action. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer day indices, minutes or abstract counts. Exact arithmetic, signed drift/slack, explicit zero vs unknown. Held structural errors blank results; valid mismatches retain derived arithmetic. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Study Planned Vs Actual Anchor Review Drift Audit

Fictional independently recorded day anchors and supplied interval integers; compare nominal vs actual-based arithmetic and signed drift. No actual schedule or interval advice.

Input CSV columns:

- study-planned-vs-actual-anchor-review-drift-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit planned_alias actual_alias interval_one interval_two claimed_first claimed_nominal claimed_actual_based claimed_drift

- study-planned-vs-actual-anchor-review-drift-audit.records.csv: scope version record_id admin observed_at evidence unit anchor role day

Example: python study_planned_vs_actual_anchor_review_drift_audit.py samples/study-planned-vs-actual-anchor-review-drift-audit.authorities.csv samples/study-planned-vs-actual-anchor-review-drift-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/study-planned-vs-actual-anchor-review-drift-audit.expected.json. Workflow diagram: diagrams/study-planned-vs-actual-anchor-review-drift-audit.svg.

## Study Deadline Backward Spacing Slack Audit

Backward arithmetic from declared fictional deadline, buffer and fixed integer gaps; signed indices and slack, truthful infeasible held. No recommendations, study schedule or notifications.

Input CSV columns:

- study-deadline-backward-spacing-slack-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- study-deadline-backward-spacing-slack-audit.records.csv: scope version record_id admin observed_at evidence unit deadline starting_day buffer gap_one gap_two claimed_r1 claimed_r2 claimed_r3 claimed_slack claimed_feasible

Example: python study_deadline_backward_spacing_slack_audit.py samples/study-deadline-backward-spacing-slack-audit.authorities.csv samples/study-deadline-backward-spacing-slack-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/study-deadline-backward-spacing-slack-audit.expected.json. Workflow diagram: diagrams/study-deadline-backward-spacing-slack-audit.svg.

## Study Three Item Indivisible Capacity Mask Audit

Three explicit indivisible fictional records, position bits 1,2,4. Enumerate eight masks under capacity and compare stated objective: max priority, max count, min minutes, lowest mask. Not an actual study recommendation or schedule.

Input CSV columns:

- study-three-item-indivisible-capacity-mask-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit capacity claimed_mask claimed_priority claimed_count claimed_minutes

- study-three-item-indivisible-capacity-mask-audit.records.csv: scope version record_id admin observed_at evidence unit item position minutes priority

Example: python study_three_item_indivisible_capacity_mask_audit.py samples/study-three-item-indivisible-capacity-mask-audit.authorities.csv samples/study-three-item-indivisible-capacity-mask-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/study-three-item-indivisible-capacity-mask-audit.expected.json. Workflow diagram: diagrams/study-three-item-indivisible-capacity-mask-audit.svg.

## Study Two Day Fifo Review Backlog Cohort Audit

Three separately evidenced synthetic cohort records; strictly FIFO opening before arrivals, unused capacity never carries to next day. Compare independent cohort, aggregate and unused claims. No actual task or study planning.

Input CSV columns:

- study-two-day-fifo-review-backlog-cohort-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit opening_alias first_alias second_alias claimed_old_rem claimed_a1_rem claimed_a2_rem claimed_end_day1 claimed_end_day2 claimed_unused1 claimed_unused2

- study-two-day-fifo-review-backlog-cohort-audit.records.csv: scope version record_id admin observed_at evidence unit alias role count capacity

Example: python study_two_day_fifo_review_backlog_cohort_audit.py samples/study-two-day-fifo-review-backlog-cohort-audit.authorities.csv samples/study-two-day-fifo-review-backlog-cohort-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/study-two-day-fifo-review-backlog-cohort-audit.expected.json. Workflow diagram: diagrams/study-two-day-fifo-review-backlog-cohort-audit.svg.

## Study Week Mask Eligible Day Offset Audit

Seven explicit fictional indexed day flags, nonempty mask; count strictly after origin, skip complete weeks and locate remaining eligible offset. No actual dates, schedule advice, calendar or reminders.

Input CSV columns:

- study-week-mask-eligible-day-offset-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- study-week-mask-eligible-day-offset-audit.records.csv: scope version record_id admin observed_at evidence unit start mask0 mask1 mask2 mask3 mask4 mask5 mask6 eligible_number claimed_m claimed_q claimed_r claimed_elapsed claimed_due

Example: python study_week_mask_eligible_day_offset_audit.py samples/study-week-mask-eligible-day-offset-audit.authorities.csv samples/study-week-mask-eligible-day-offset-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/study-week-mask-eligible-day-offset-audit.expected.json. Workflow diagram: diagrams/study-week-mask-eligible-day-offset-audit.svg.

## Study Six Position Topic Run Transition Audit

Exactly six distinct synthetic topic-position records, two declared topic aliases. Count role totals, adjacent transitions, longest same-role run and supplied bound. Valid truthful out-of-bound held; no real study sequencing advice.

Input CSV columns:

- study-six-position-topic-run-transition-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit topic_a topic_b bound claimed_a claimed_b claimed_transitions claimed_longest claimed_within

- study-six-position-topic-run-transition-audit.records.csv: scope version record_id admin observed_at evidence unit position topic

Example: python study_six_position_topic_run_transition_audit.py samples/study-six-position-topic-run-transition-audit.authorities.csv samples/study-six-position-topic-run-transition-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/study-six-position-topic-run-transition-audit.expected.json. Workflow diagram: diagrams/study-six-position-topic-run-transition-audit.svg.
