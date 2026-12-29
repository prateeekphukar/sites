# Peedeefff | Batch 27 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Fabricated aliases only, no actual worker/client, surveillance or time tracking capture, payroll, labor law, tax, invoice/contract/payment, pricing recommendation or external action. Explicit supplied simulated policies only. Evidence timestamps and cutoff require explicit timezone; synthetic time coordinates are integer minutes 0..2880 independent of real clock, range half-open [start,end); no timezone/DST inference. IDs case-sensitive after trimming edges; wholly blank rows ignored, populated missing logical key held. Known required declared counts retained if admin missing. Blank != zero, numeric input fields reject nonfinite/malformed/negative where disallowed. Each standalone list limited by explicit bounded count up to 50; overlap and rate-version scopes exactly two. Computed aggregates are descriptive record arithmetic. Invalid CSV structure/cutoff exit 2; held statuses JSON exit 0 do not certify success.

Run from this directory: python -m unittest -v test_utilities.py.

## Freelance Session Boundary Pause Net Split

Synthetic entered integer minute range [start,end) 0..2880 and strictly interior supplied boundary, up to 50 uniquely evidenced pauses nested within session. Complete explicit pause inventory; empty only affirmed. Expand bounded unit minutes for pause union (overlap counted once), intersect each side, compare independent before/after record separately even if totals equal. No actual time capture, payroll, billable allocation, policy selection or payment.

Input CSV columns:

- freelance-session-boundary-pause-net-split.sessions.csv: work_scope session revision start_min end_min boundary_min expected_pauses complete_pause_log no_pauses_affirmed session_admin evidence_from snapshot_at evidence

- freelance-session-boundary-pause-net-split.pauses.csv: work_scope session revision pause_id start_min end_min observation_id observed_at evidence

- freelance-session-boundary-pause-net-split.reported.csv: work_scope session revision reported_before reported_after report_id observed_at evidence

Example: python freelance_session_boundary_pause_net_split.py samples/freelance-session-boundary-pause-net-split.sessions.csv samples/freelance-session-boundary-pause-net-split.pauses.csv samples/freelance-session-boundary-pause-net-split.reported.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/freelance-session-boundary-pause-net-split.expected.json. Workflow diagram: diagrams/freelance-session-boundary-pause-net-split.svg.

## Freelance Overlap Exclusive Minute Allocation

Synthetic reporting window and exactly two distinct project session records within [start,end), bounded integer minutes 0..2880. Intersection remains contested, exclusive durations per project and unique union satisfy conservation; touching has zero contested. No resolution of contested attribution, actual billing/time capture or worker data.

Input CSV columns:

- freelance-overlap-exclusive-minute-allocation.windows.csv: work_alias period revision window_start window_end complete_pair window_admin evidence_from snapshot_at evidence

- freelance-overlap-exclusive-minute-allocation.sessions.csv: work_alias period revision project session_id start_min end_min observed_at evidence

Example: python freelance_overlap_exclusive_minute_allocation.py samples/freelance-overlap-exclusive-minute-allocation.windows.csv samples/freelance-overlap-exclusive-minute-allocation.sessions.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/freelance-overlap-exclusive-minute-allocation.expected.json. Workflow diagram: diagrams/freelance-overlap-exclusive-minute-allocation.svg.

## Freelance Rounding Level Minute Comparison

Explicit synthetic client/day/policy group, supplied increment 1..60, complete distinct duration list up to 50 and explicit empty-list affirmation. Exact, per-session integer ceiling and pooled ceiling independently derived; all bounded totals <=2880. Optional independently recorded rule/quantity compared exactly; absent record distinct. No choosing policy, billable amounts, tax/payroll or recommendation.

Input CSV columns:

- freelance-rounding-level-minute-comparison.groups.csv: client day policy_alias revision increment_minutes expected_sessions complete_list no_sessions_affirmed group_admin evidence_from snapshot_at evidence

- freelance-rounding-level-minute-comparison.durations.csv: client day policy_alias revision session_id duration_minutes observation_id observed_at evidence

- freelance-rounding-level-minute-comparison.reported.csv: client day policy_alias revision rule recorded_minutes report_id observed_at evidence

Example: python freelance_rounding_level_minute_comparison.py samples/freelance-rounding-level-minute-comparison.groups.csv samples/freelance-rounding-level-minute-comparison.durations.csv samples/freelance-rounding-level-minute-comparison.reported.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/freelance-rounding-level-minute-comparison.expected.json. Workflow diagram: diagrams/freelance-rounding-level-minute-comparison.svg.

## Freelance Rate Version Window Minute Split

Synthetic session interval and exactly two distinct user-entered rate-version intervals. Clip both to session, per-minute exactly-one coverage, gaps/overlap diagnosed; contribution and total only complete. Integer fictional points per minute (0 valid, up to 1,000,000), not currency. If independent breakdown and total supplied require exact version minutes/points and total; both absent distinct. No choosing rates, actual fees or billing.

Input CSV columns:

- freelance-rate-version-window-minute-split.sessions.csv: session client project revision start_min end_min session_admin evidence_from snapshot_at evidence

- freelance-rate-version-window-minute-split.windows.csv: session client project revision rate_version start_min end_min points_per_minute window_id observed_at evidence

- freelance-rate-version-window-minute-split.breakdown.csv: session client project revision rate_version recorded_minutes recorded_points breakdown_id observed_at evidence

- freelance-rate-version-window-minute-split.totals.csv: session client project revision recorded_total total_id observed_at evidence

Example: python freelance_rate_version_window_minute_split.py samples/freelance-rate-version-window-minute-split.sessions.csv samples/freelance-rate-version-window-minute-split.windows.csv samples/freelance-rate-version-window-minute-split.breakdown.csv samples/freelance-rate-version-window-minute-split.totals.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/freelance-rate-version-window-minute-split.expected.json. Workflow diagram: diagrams/freelance-rate-version-window-minute-split.svg.

## Freelance Retainer Carry Cohort Expiry Cap

Synthetic dated carry-cohort and supplied policy receipt only. Expiry <= explicit cutoff day excluded; cap applies to eligible prior carry in explicit unique positive priority order, then use accepted carry in same order before fresh, only that supplied policy. Complete explicit cohort list (<=50) and independent usage, zero cohorts only affirmed. Input minutes 0..2880, days 0..3650. Aggregate conservation and overage descriptive, no contract, policy, actual charges or pricing recommendations.

Input CSV columns:

- freelance-retainer-carry-cohort-expiry-cap.periods.csv: scenario period revision cutoff_day carry_cap fresh_minutes expected_cohorts complete_cohorts no_cohorts_affirmed consumption_rule policy_receipt period_admin evidence_from snapshot_at evidence

- freelance-retainer-carry-cohort-expiry-cap.cohorts.csv: scenario period revision cohort remainder_minutes expiry_day priority cohort_id observed_at evidence

- freelance-retainer-carry-cohort-expiry-cap.usage.csv: scenario period revision used_minutes usage_id observed_at evidence

Example: python freelance_retainer_carry_cohort_expiry_cap.py samples/freelance-retainer-carry-cohort-expiry-cap.periods.csv samples/freelance-retainer-carry-cohort-expiry-cap.cohorts.csv samples/freelance-retainer-carry-cohort-expiry-cap.usage.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/freelance-retainer-carry-cohort-expiry-cap.expected.json. Workflow diagram: diagrams/freelance-retainer-carry-cohort-expiry-cap.svg.

## Freelance Time Export Revision Delta Reconcile

Synthetic stable record/project and separately declared original receipt and distinct replacement revision. Complete replacement count and distinct segment evidence; zero segments requires explicit void with independent evidence, nonvoid has >=1. Sum new minutes only, delta=new-old; compare signed adjustment linked exact revisions. Explicit zero delta valid, never create an export, invoice, charge or adjustment action.

Input CSV columns:

- freelance-time-export-revision-delta-reconcile.records.csv: record_alias project old_revision current_revision original_minutes original_receipt replacement_state expected_segments complete_inventory void_evidence record_admin evidence_from snapshot_at evidence

- freelance-time-export-revision-delta-reconcile.segments.csv: record_alias project revision segment_id minutes observation_id observed_at evidence

- freelance-time-export-revision-delta-reconcile.adjustments.csv: record_alias project old_revision current_revision adjustment_minutes adjustment_id observed_at evidence

Example: python freelance_time_export_revision_delta_reconcile.py samples/freelance-time-export-revision-delta-reconcile.records.csv samples/freelance-time-export-revision-delta-reconcile.segments.csv samples/freelance-time-export-revision-delta-reconcile.adjustments.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/freelance-time-export-revision-delta-reconcile.expected.json. Workflow diagram: diagrams/freelance-time-export-revision-delta-reconcile.svg.
