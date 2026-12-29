# Peedeefff | Batch 29 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic fictional practice aliases, points and supplied rules only. No real student records, school/course identities, recommendations, actual grade or policy decisions, predictions, educational access, coursework answers or external actions. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Fractions retain exact integer numerator and denominator; integer basis points use floor after exact arithmetic, undefined denominator has null basis points. Exact cross-products determine normalized order; never compare rounded display. Quality-point ratio has floor units in the supplied fictional scale. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Academic Drop Normalized Score Exclusion Audit

Complete synthetic inventory; compare exact normalized scores, protect supplied records, break ties by unique priority and remove both points. Independent reported alias/receipt is required. No grading action.

Input CSV columns:

- academic-drop-normalized-score-exclusion-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence rule recorded_drop recorded_receipt

- academic-drop-normalized-score-exclusion-audit.records.csv: scope version record_id admin observed_at evidence earned max_points protected priority

Example: python academic_drop_normalized_score_exclusion_audit.py samples/academic-drop-normalized-score-exclusion-audit.authorities.csv samples/academic-drop-normalized-score-exclusion-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/academic-drop-normalized-score-exclusion-audit.expected.json. Workflow diagram: diagrams/academic-drop-normalized-score-exclusion-audit.svg.

## Academic Remaining Point Target Feasibility

Arithmetic only: exact ceiling threshold, remaining maximum and bounded integer attainable fractions. Aligned means complete evidence arithmetic, not target feasibility. No prediction or recommendation.

Input CSV columns:

- academic-remaining-point-target-feasibility.authorities.csv: scope version expected complete admin from_at observed_at evidence policy_receipt

- academic-remaining-point-target-feasibility.records.csv: scope version record_id admin observed_at evidence earned_so_far possible_so_far remaining_max target_bps

Example: python academic_remaining_point_target_feasibility.py samples/academic-remaining-point-target-feasibility.authorities.csv samples/academic-remaining-point-target-feasibility.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/academic-remaining-point-target-feasibility.expected.json. Workflow diagram: diagrams/academic-remaining-point-target-feasibility.svg.

## Academic Attempt Selection Cap Reconcile

Select latest explicitly graded sequence or exact highest normalized fraction (latest tie), floor integer bps after selection, then apply declared cap. Pending has blank points and maximum in this utility. Independent recorded ID and cap required.

Input CSV columns:

- academic-attempt-selection-cap-reconcile.authorities.csv: scope version expected complete admin from_at observed_at evidence rule cap_bps reported_attempt reported_cap_bps reported_receipt

- academic-attempt-selection-cap-reconcile.records.csv: scope version record_id admin observed_at evidence sequence state earned max_points

Example: python academic_attempt_selection_cap_reconcile.py samples/academic-attempt-selection-cap-reconcile.authorities.csv samples/academic-attempt-selection-cap-reconcile.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/academic-attempt-selection-cap-reconcile.expected.json. Workflow diagram: diagrams/academic-attempt-selection-cap-reconcile.svg.

## Academic Status Conditioned Point Population

Four explicit states govern numerator and denominator. Missing zero is not inferred: requires explicit zero. Excused excluded, not graded pending contributes only hypothetical final range. Null basis points for undefined ratio.

Input CSV columns:

- academic-status-conditioned-point-population.authorities.csv: scope version expected complete admin from_at observed_at evidence policy_receipt

- academic-status-conditioned-point-population.records.csv: scope version record_id admin observed_at evidence state earned max_points

Example: python academic_status_conditioned_point_population.py samples/academic-status-conditioned-point-population.authorities.csv samples/academic-status-conditioned-point-population.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/academic-status-conditioned-point-population.expected.json. Workflow diagram: diagrams/academic-status-conditioned-point-population.svg.

## Academic Explicit Late Step Deduction Reconcile

Fictional integer offsets, grace then ceiling step and protective floor capped at original. Compare independent reported adjusted result. This is not an actual late policy or grade advice.

Input CSV columns:

- academic-explicit-late-step-deduction-reconcile.authorities.csv: scope version expected complete admin from_at observed_at evidence grace step deduction floor_points policy_receipt

- academic-explicit-late-step-deduction-reconcile.records.csv: scope version record_id admin observed_at evidence due submitted original max_points reported_adjusted reported_receipt

Example: python academic_explicit_late_step_deduction_reconcile.py samples/academic-explicit-late-step-deduction-reconcile.authorities.csv samples/academic-explicit-late-step-deduction-reconcile.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/academic-explicit-late-step-deduction-reconcile.expected.json. Workflow diagram: diagrams/academic-explicit-late-step-deduction-reconcile.svg.

## Academic Repeat Credit Quality Point Reconcile

Distinct synthetic course aliases and explicit independent decisions. Separate attempted, quality-weighted arithmetic and claimed earned credits; excess held, never clipped. No official GPA or degree/credit determination.

Input CSV columns:

- academic-repeat-credit-quality-point-reconcile.authorities.csv: scope version expected complete admin from_at observed_at evidence credit_cap scale_max policy_receipt

- academic-repeat-credit-quality-point-reconcile.records.csv: scope version record_id admin observed_at evidence course state credits include_quality quality_per_credit earned_credit decision_receipt

Example: python academic_repeat_credit_quality_point_reconcile.py samples/academic-repeat-credit-quality-point-reconcile.authorities.csv samples/academic-repeat-credit-quality-point-reconcile.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/academic-repeat-credit-quality-point-reconcile.expected.json. Workflow diagram: diagrams/academic-repeat-credit-quality-point-reconcile.svg.
