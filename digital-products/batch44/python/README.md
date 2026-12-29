# Peedeefff | Batch 44 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic administrative salon arithmetic records only; no actual services/treatment timing advice, calendars or bookings, real people, contact, allocation, or external operations. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer minute/count/flag records; exact case-sensitive aliases, canonical field-edge trim and literal NULL/NONE states as specified. Explicit zero vs unknown. Held structural errors blank results; valid mismatches retain arithmetic. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Salon Three Phase Staff Vs Station Occupancy Audit

Abstract supplied integer minute records, four phases A/G/F/C and explicitly evidenced released gap; station spans all, staff only occupied phases. No salon treatment timing, scheduling or booking advice.

Input CSV columns:

- salon-three-phase-staff-vs-station-occupancy-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit start claimed_gap_start claimed_gap_end claimed_end claimed_station claimed_staff claimed_released

- salon-three-phase-staff-vs-station-occupancy-audit.records.csv: scope version record_id admin observed_at evidence unit phase minutes staff_state release_receipt

Example: python salon_three_phase_staff_vs_station_occupancy_audit.py samples/salon-three-phase-staff-vs-station-occupancy-audit.authorities.csv samples/salon-three-phase-staff-vs-station-occupancy-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/salon-three-phase-staff-vs-station-occupancy-audit.expected.json. Workflow diagram: diagrams/salon-three-phase-staff-vs-station-occupancy-audit.svg.

## Salon Two Resource Grid Slot Intersection Audit

Two independently evidenced synthetic half-open resource ranges; intersect and count grid-aligned complete intervals, all integer minutes. Grid is congruence relative to origin; no-slot explicit NULL first/last (blank is missing). No calendar, booking, actual salon timing or recommendations.

Input CSV columns:

- salon-two-resource-grid-slot-intersection-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit duration grid_step origin claimed_lo claimed_hi claimed_count claimed_first claimed_last

- salon-two-resource-grid-slot-intersection-audit.records.csv: scope version record_id admin observed_at evidence unit resource role start end

Example: python salon_two_resource_grid_slot_intersection_audit.py samples/salon-two-resource-grid-slot-intersection-audit.authorities.csv samples/salon-two-resource-grid-slot-intersection-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/salon-two-resource-grid-slot-intersection-audit.expected.json. Workflow diagram: diagrams/salon-two-resource-grid-slot-intersection-audit.svg.

## Salon Three Request Distinct Station Matching Audit

Three distinct synthetic request aliases, three distinct station aliases and explicit 0/1 allowed matrix; enumerate 3! assignments, compare claim eligibility, count and lexicographic first. No actual allocation or booking.

Input CSV columns:

- salon-three-request-distinct-station-matching-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit station_x station_y station_z claimed_a claimed_b claimed_c claimed_count claimed_first_a claimed_first_b claimed_first_c

- salon-three-request-distinct-station-matching-audit.records.csv: scope version record_id admin observed_at evidence unit request position allow_x allow_y allow_z

Example: python salon_three_request_distinct_station_matching_audit.py samples/salon-three-request-distinct-station-matching-audit.authorities.csv samples/salon-three-request-distinct-station-matching-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/salon-three-request-distinct-station-matching-audit.expected.json. Workflow diagram: diagrams/salon-three-request-distinct-station-matching-audit.svg.

## Salon Three Service Precedence Parallel Span Audit

Synthetic precedence arithmetic A before B and C concurrent, C separately identified resource not A/B. Max span vs summed duration and overlap, independent claims. No actual service timing advice, treatment, staffing or calendar actions.

Input CSV columns:

- salon-three-service-precedence-parallel-span-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit start claimed_a_end claimed_b_start claimed_b_end claimed_c_end claimed_elapsed claimed_sum claimed_overlap

- salon-three-service-precedence-parallel-span-audit.records.csv: scope version record_id admin observed_at evidence unit role resource duration

Example: python salon_three_service_precedence_parallel_span_audit.py samples/salon-three-service-precedence-parallel-span-audit.authorities.csv samples/salon-three-service-precedence-parallel-span-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/salon-three-service-precedence-parallel-span-audit.expected.json. Workflow diagram: diagrams/salon-three-service-precedence-parallel-span-audit.svg.

## Salon Duration Snapshot Override Precedence Audit

Four independent synthetic snapshot/override records; exact historical vs current revision, precedence appointment then provider then default; explicit NONE absent (not blank). Historical record preserved. No treatment duration advice or schedule change.

Input CSV columns:

- salon-duration-snapshot-override-precedence-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit historic_revision current_revision claimed_effective claimed_source claimed_historic claimed_delta

- salon-duration-snapshot-override-precedence-audit.records.csv: scope version record_id admin observed_at evidence unit role data_revision state duration

Example: python salon_duration_snapshot_override_precedence_audit.py samples/salon-duration-snapshot-override-precedence-audit.authorities.csv samples/salon-duration-snapshot-override-precedence-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/salon-duration-snapshot-override-precedence-audit.expected.json. Workflow diagram: diagrams/salon-duration-snapshot-override-precedence-audit.svg.

## Salon Three Addon Included Minute Closure Audit

Three separate synthetic add-on aliases with eligibility and included flags, count quantities and declared unit minutes; included quantities contribute zero extra, explicit ineligible positive selection held. No actual add-on recommendation, booking, service or treatment timing advice.

Input CSV columns:

- salon-three-addon-included-minute-closure-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit base claimed_added claimed_total claimed_selected claimed_included

- salon-three-addon-included-minute-closure-audit.records.csv: scope version record_id admin observed_at evidence unit addon eligibility included qty unit_minutes claimed_extra

Example: python salon_three_addon_included_minute_closure_audit.py samples/salon-three-addon-included-minute-closure-audit.authorities.csv samples/salon-three-addon-included-minute-closure-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/salon-three-addon-included-minute-closure-audit.expected.json. Workflow diagram: diagrams/salon-three-addon-included-minute-closure-audit.svg.

Adversarial fixtures: in each example substitute its *.adversarial.csv for the matching authority/record input, then compare corresponding *.adversarial.expected.json. Each is verified separately by actual CLI tests.
