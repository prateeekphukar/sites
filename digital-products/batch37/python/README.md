# Peedeefff | Batch 37 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic abstract signage arithmetic metadata only; no actual display, schedule, access, audience, advertising, payment or delivery claims, content or external action. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer seconds, milliseconds, counts and supplied claims. Explicit zero vs unknown; complete-play first/last null with zero complete count. Displayed basis points floor only. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Signage Periodic Slot Complete Play Window Audit

Synthetic half-open window and periodic slot integer seconds. Count complete starts and ends, not overlapping partial plays; blank first/last only for zero matches. No actual display schedule or delivery claim.

Input CSV columns:

- signage-periodic-slot-complete-play-window-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- signage-periodic-slot-complete-play-window-audit.records.csv: scope version record_id admin observed_at evidence unit epoch loop offset duration window_start window_end claimed_count claimed_first claimed_last

Example: python signage_periodic_slot_complete_play_window_audit.py samples/signage-periodic-slot-complete-play-window-audit.authorities.csv samples/signage-periodic-slot-complete-play-window-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/signage-periodic-slot-complete-play-window-audit.expected.json. Workflow diagram: diagrams/signage-periodic-slot-complete-play-window-audit.svg.

## Signage Unequal Slot Airtime Denominator Audit

Three explicit synthetic content roles; unequal durations times multiplicities, full-airtime denominator, floor integer basis points, count share diagnostic only. No audience, ad delivery or performance claim.

Input CSV columns:

- signage-unequal-slot-airtime-denominator-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit claimed_target claimed_full claimed_bps

- signage-unequal-slot-airtime-denominator-audit.records.csv: scope version record_id admin observed_at evidence unit role duration count

Example: python signage_unequal_slot_airtime_denominator_audit.py samples/signage-unequal-slot-airtime-denominator-audit.authorities.csv samples/signage-unequal-slot-airtime-denominator-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/signage-unequal-slot-airtime-denominator-audit.expected.json. Workflow diagram: diagrams/signage-unequal-slot-airtime-denominator-audit.svg.

## Signage Nested Playlist Multiplicity Duration Audit

Synthetic two-level record model, one root direct alias and two child aliases. Multiplicity applies inside child and on child references, not deduplicated. Compare counts and duration at child/root separately, no actual playlists or scheduling.

Input CSV columns:

- signage-nested-playlist-multiplicity-duration-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit child_repeat claimed_child_count claimed_child_duration claimed_root_count claimed_root_duration

- signage-nested-playlist-multiplicity-duration-audit.records.csv: scope version record_id admin observed_at evidence unit container alias duration repeat

Example: python signage_nested_playlist_multiplicity_duration_audit.py samples/signage-nested-playlist-multiplicity-duration-audit.authorities.csv samples/signage-nested-playlist-multiplicity-duration-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/signage-nested-playlist-multiplicity-duration-audit.expected.json. Workflow diagram: diagrams/signage-nested-playlist-multiplicity-duration-audit.svg.

## Signage Daypart Priority Partition Audit

Synthetic abstract horizon [0,H) and two half-open overrides. Partition by all boundaries, higher explicit priority wins, equal highest conflict held even truthful; no actual scheduling or ad access.

Input CSV columns:

- signage-daypart-priority-partition-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit horizon claimed_base claimed_b claimed_c claimed_conflict claimed_total

- signage-daypart-priority-partition-audit.records.csv: scope version record_id admin observed_at evidence unit alias start end priority

Example: python signage_daypart_priority_partition_audit.py samples/signage-daypart-priority-partition-audit.authorities.csv samples/signage-daypart-priority-partition-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/signage-daypart-priority-partition-audit.expected.json. Workflow diagram: diagrams/signage-daypart-priority-partition-audit.svg.

## Signage Cycle Phase Circular Distance Audit

Abstract integer millisecond observations from exactly two distinct declared screen aliases, with independent record IDs and evidence receipts. Compare shortest circular phase distance vs linear diagnostic and explicit tolerance bounded by floor(loop/2), independent phase, distance and flag claims. No device clock adjustment.

Input CSV columns:

- signage-cycle-phase-circular-distance-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit screen_a screen_b loop tolerance claimed_phase_a claimed_phase_b claimed_circular claimed_within

- signage-cycle-phase-circular-distance-audit.records.csv: scope version record_id admin observed_at evidence unit screen_alias event_ms

Example: python signage_cycle_phase_circular_distance_audit.py samples/signage-cycle-phase-circular-distance-audit.authorities.csv samples/signage-cycle-phase-circular-distance-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/signage-cycle-phase-circular-distance-audit.expected.json. Workflow diagram: diagrams/signage-cycle-phase-circular-distance-audit.svg.

## Signage Counter Generation Reset Delta Audit

Synthetic logical count aliases; same generation requires two distinct ordered observations and no reset fields; changed generation requires one explicitly linked reset between them, with old terminal and new opening. Sequence order strict; evidence timestamps nondecreasing. No audience or actual counter/device interaction.

Input CSV columns:

- signage-counter-generation-reset-delta-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit logical_counter claimed_pre claimed_post claimed_total

- signage-counter-generation-reset-delta-audit.records.csv: scope version record_id admin observed_at evidence unit role logical_counter sequence generation count from_generation to_generation old_terminal new_opening

Example: python signage_counter_generation_reset_delta_audit.py samples/signage-counter-generation-reset-delta-audit.authorities.csv samples/signage-counter-generation-reset-delta-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/signage-counter-generation-reset-delta-audit.expected.json. Workflow diagram: diagrams/signage-counter-generation-reset-delta-audit.svg.
