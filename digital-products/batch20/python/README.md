# Peedeefff | Batch 20 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read supplied CSV only, JSON to stdout. No authentication, actual workouts, actual bookings, personal records, photographs, wardrobe styling, external data or external actions. All fixtures are invented aliases. These are evidence review tools, not training, health, travel, styling or shopping advice or verification of real-world events. Use copied records; held rows require human review. A held result is not a completed reconciliation. Evidence timestamps and cutoff require explicit timezone; cutoff inclusive. Date-only local calendar fields are strict ISO; compare closed record windows to UTC cutoff date without inferred local timezone. Wholly blank input rows ignored, populated missing logical keys held. Headers exact names (additional columns ignored); UTF-8; IDs case-sensitive, all field edges trimmed. Quantities are declared numeric record metadata, counts or same-unit external-load arithmetic only. Ratio strings rounded to six decimals; zero denominator null. Exit 2 means invalid input file/cutoff. Statuses are JSON; exit 0 does not imply all aligned. No automatic changes.

Run from this directory: `python -m unittest -v test_utilities.py`.

## Workout Planned Set Record Coverage

Synthetic session/routine revision/exercise/set aliases, explicit recorded performed/skipped state and nonnegative whole repetitions. Skipped must explicitly record zero repetitions; performed zero also valid metadata. Recorded coverage includes both states, not physiological completion. No routine, training, health, injury, body metrics or advice.

Input columns:

- `workout-planned-set-record-coverage.required.csv`: `session revision exercise set_key required baseline_admin snapshot_at evidence`

- `workout-planned-set-record-coverage.observations.csv`: `session revision exercise set_key state reps observation_id observed_at evidence`

Example: `python workout_planned_set_record_coverage.py samples/workout-planned-set-record-coverage.required.csv samples/workout-planned-set-record-coverage.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/workout-planned-set-record-coverage.expected.json`. Workflow diagram: [SVG](diagrams/workout-planned-set-record-coverage.svg).

## Workout External Load Volume Reconcile

External load metadata only; no body mass inference. Explicit same declared kg or lb plus repetitions as nonnegative integer; load and declared total nonnegative decimals to six places. Complete exact context/set evidence only before sum and signed difference. Zero load/reps recorded valid; blank invalid. No conversion, target setting, training/fitness advice, scores or personal records.

Input columns:

- `workout-external-load-volume-reconcile.totals.csv`: `session exercise equipment revision mass_unit reported_total total_admin snapshot_at evidence`

- `workout-external-load-volume-reconcile.required.csv`: `session exercise equipment revision mass_unit set_key baseline_admin snapshot_at evidence`

- `workout-external-load-volume-reconcile.observations.csv`: `session exercise equipment revision mass_unit set_key load reps observation_id observed_at evidence`

Example: `python workout_external_load_volume_reconcile.py samples/workout-external-load-volume-reconcile.totals.csv samples/workout-external-load-volume-reconcile.required.csv samples/workout-external-load-volume-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/workout-external-load-volume-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/workout-external-load-volume-reconcile.svg).

## Travel Booking Revision Field Reconcile

Synthetic required booking keys/type/revision; expected/observed offset timestamps compared as UTC instants, no timezone or route guessing. Explicit untimed has both time fields blank; not_booked has absent reference intentionally, cancelled/confirmed require synthetic alias. Explicit evidence_from through cutoff freshness; matching is metadata only, not actual confirmed booking or feasibility.

Input columns:

- `travel-booking-revision-field-reconcile.required.csv`: `trip booking_key booking_type revision timing_mode start end reference_alias expected_state required baseline_admin evidence_from snapshot_at evidence`

- `travel-booking-revision-field-reconcile.observations.csv`: `trip booking_key booking_type revision timing_mode start end reference_alias observed_state observation_id observed_at evidence`

Example: `python travel_booking_revision_field_reconcile.py samples/travel-booking-revision-field-reconcile.required.csv samples/travel-booking-revision-field-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/travel-booking-revision-field-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/travel-booking-revision-field-reconcile.svg).

## Travel Accommodation Night Coverage Audit

Synthetic one-group trip local calendar date window [start,end), future dates may be declared, no offset or midnight inference. Separate booked intervals and exact matching recorded confirmed alias/state; union nights, gaps, overlap depth; invalid or nonconfirmed records held and excluded from known union. Zero-night allowed only no lodging records. Actual lodging safety or booking status not verified. No actual bookings, traveler data, locations or recommendations.

Input columns:

- `travel-accommodation-night-coverage-audit.windows.csv`: `trip group_alias revision start_date end_date window_admin snapshot_at evidence`

- `travel-accommodation-night-coverage-audit.bookings.csv`: `trip group_alias revision lodging_key reference_alias start_date end_date booking_admin snapshot_at evidence`

- `travel-accommodation-night-coverage-audit.observations.csv`: `trip group_alias revision lodging_key reference_alias start_date end_date state observation_id observed_at evidence`

Example: `python travel_accommodation_night_coverage_audit.py samples/travel-accommodation-night-coverage-audit.windows.csv samples/travel-accommodation-night-coverage-audit.bookings.csv samples/travel-accommodation-night-coverage-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/travel-accommodation-night-coverage-audit.expected.json`. Workflow diagram: [SVG](diagrams/travel-accommodation-night-coverage-audit.svg).

## Wardrobe Outfit Item Availability Audit

Synthetic versioned outfit plan/date/item plus exact asset revision and recorded date/state. Same declared local date (no timezone inference), evidence cutoff; independently observed available/laundry/repair/unavailable, optional excluded, unknown held. Conflicting same-item/day evidence across separate plans is held; observations in another plan are never automatically carried over. No clothing recommendations, body size, photos, brands, styling, shopping or readiness guarantee.

Input columns:

- `wardrobe-outfit-item-availability-audit.required.csv`: `outfit plan_date plan_revision item asset_revision category required baseline_admin snapshot_at evidence`

- `wardrobe-outfit-item-availability-audit.observations.csv`: `outfit plan_date plan_revision item asset_revision state availability_date observation_id observed_at evidence`

Example: `python wardrobe_outfit_item_availability_audit.py samples/wardrobe-outfit-item-availability-audit.required.csv samples/wardrobe-outfit-item-availability-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/wardrobe-outfit-item-availability-audit.expected.json`. Workflow diagram: [SVG](diagrams/wardrobe-outfit-item-availability-audit.svg).

## Wardrobe Item Wear Day Count Reconcile

One closed inclusive date interval per item in a run. Explicit complete-log declaration and zero-events affirmation required when no events, distinct evidenced date per item/day, exact category/revision and cutoff. Compare opening plus recorded days to reported closing only complete. No styling, care advice, cost-per-wear, real identities, brands/photos or shopping.

Input columns:

- `wardrobe-item-wear-day-count-reconcile.intervals.csv`: `item category revision start_date end_date opening_count closing_count complete_log zero_events_affirmed interval_admin snapshot_at evidence`

- `wardrobe-item-wear-day-count-reconcile.events.csv`: `item category revision wear_date event_id observed_at evidence`

Example: `python wardrobe_item_wear_day_count_reconcile.py samples/wardrobe-item-wear-day-count-reconcile.intervals.csv samples/wardrobe-item-wear-day-count-reconcile.events.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/wardrobe-item-wear-day-count-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/wardrobe-item-wear-day-count-reconcile.svg).
