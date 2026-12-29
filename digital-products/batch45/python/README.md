# Peedeefff | Batch 45 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic abstract timecode and count metadata only; no actual music, audio, video, media, content, file processing or manipulation, synchronization or external operations. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer rate numerators/denominators and frame counts; explicit literal conventions, canonical field-edge trim, half-up integer quotient/remainder (ties upward). Signed derived deltas and explicit zero vs unknown. Held structural errors blank results; valid mismatches retain arithmetic. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Timecode 2997 Drop Label Index Audit

Synthetic numeric label metadata only, explicit nominal30 actual30000/1001 DF convention. Skip forbidden labels at non-tenth-minute boundaries, compare nominal and adjusted index. No actual media, music, audio/video or file processing.

Input CSV columns:

- timecode-2997-drop-label-index-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit nominal numerator denominator convention claimed_nominal_index claimed_skipped claimed_index

- timecode-2997-drop-label-index-audit.records.csv: scope version record_id admin observed_at evidence unit hours minutes seconds frame

Example: python timecode_2997_drop_label_index_audit.py samples/timecode-2997-drop-label-index-audit.authorities.csv samples/timecode-2997-drop-label-index-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/timecode-2997-drop-label-index-audit.expected.json. Workflow diagram: diagrams/timecode-2997-drop-label-index-audit.svg.

## Timecode 24H Single Rollover Duration Audit

Two independent synthetic NDF24 index observations, one explicit wrap only when end<start. Distinguish half-open difference from inclusive count. No timeline, media or file operations.

Input CSV columns:

- timecode-24h-single-rollover-duration-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit convention nominal wrap claimed_normal_end claimed_exclusive claimed_inclusive

- timecode-24h-single-rollover-duration-audit.records.csv: scope version record_id admin observed_at evidence unit role index

Example: python timecode_24h_single_rollover_duration_audit.py samples/timecode-24h-single-rollover-duration-audit.authorities.csv samples/timecode-24h-single-rollover-duration-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/timecode-24h-single-rollover-duration-audit.expected.json. Workflow diagram: diagrams/timecode-24h-single-rollover-duration-audit.svg.

## Timecode Three Segment Rational Rounding Drift Audit

Three ordered abstract numeric frame-count members and two independently evidenced rational rates; exact quotient/remainder half-up, compare individual vs aggregate rounding. No actual retiming/media/audio/video.

Input CSV columns:

- timecode-three-segment-rational-rounding-drift-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit claimed_individual claimed_aggregate claimed_delta

- timecode-three-segment-rational-rounding-drift-audit.records.csv: scope version record_id admin observed_at evidence unit role position numerator denominator frames claimed_rounded

Example: python timecode_three_segment_rational_rounding_drift_audit.py samples/timecode-three-segment-rational-rounding-drift-audit.authorities.csv samples/timecode-three-segment-rational-rounding-drift-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/timecode-three-segment-rational-rounding-drift-audit.expected.json. Workflow diagram: diagrams/timecode-three-segment-rational-rounding-drift-audit.svg.

## Timecode Preserve Count Vs Duration Ratio Audit

Abstract independent frame-count and rational rate metadata. Compare nearest duration-equivalent target count vs unchanged count duration, round milliseconds half-up before signed difference. No audio/video or file conversion.

Input CSV columns:

- timecode-preserve-count-vs-duration-ratio-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit claimed_target_count claimed_source_ms claimed_unchanged_ms claimed_delta

- timecode-preserve-count-vs-duration-ratio-audit.records.csv: scope version record_id admin observed_at evidence unit role numerator denominator frames

Example: python timecode_preserve_count_vs_duration_ratio_audit.py samples/timecode-preserve-count-vs-duration-ratio-audit.authorities.csv samples/timecode-preserve-count-vs-duration-ratio-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/timecode-preserve-count-vs-duration-ratio-audit.expected.json. Workflow diagram: diagrams/timecode-preserve-count-vs-duration-ratio-audit.svg.

## Timecode Ndf Nominal Clock Drift Audit

Synthetic NDF rate metadata for explicit nominal 24/30/60 and actual nominal*1000/1001. Calculate half-up milliseconds individually and signed difference. No clock/device synchronization, media processing or advice.

Input CSV columns:

- timecode-ndf-nominal-clock-drift-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit convention claimed_nominal_ms claimed_actual_ms claimed_delta

- timecode-ndf-nominal-clock-drift-audit.records.csv: scope version record_id admin observed_at evidence unit role nominal numerator denominator frames

Example: python timecode_ndf_nominal_clock_drift_audit.py samples/timecode-ndf-nominal-clock-drift-audit.authorities.csv samples/timecode-ndf-nominal-clock-drift-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/timecode-ndf-nominal-clock-drift-audit.expected.json. Workflow diagram: diagrams/timecode-ndf-nominal-clock-drift-audit.svg.

## Timecode Frame To Sample Boundary Rational Audit

Synthetic rational count mapping only: independently supplied frame rate, count and sample-rate number; derive exact floor, remainder, ceiling and nearest half-up. No actual audio, music, audio/video sampling, editing, file or timeline operations.

Input CSV columns:

- timecode-frame-to-sample-boundary-rational-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit claimed_denominator claimed_floor claimed_remainder claimed_ceil claimed_nearest

- timecode-frame-to-sample-boundary-rational-audit.records.csv: scope version record_id admin observed_at evidence unit role numerator denominator value

Example: python timecode_frame_to_sample_boundary_rational_audit.py samples/timecode-frame-to-sample-boundary-rational-audit.authorities.csv samples/timecode-frame-to-sample-boundary-rational-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/timecode-frame-to-sample-boundary-rational-audit.expected.json. Workflow diagram: diagrams/timecode-frame-to-sample-boundary-rational-audit.svg.

Adversarial fixtures: in each example substitute its *.adversarial.csv for the matching authority/record input, then compare corresponding *.adversarial.expected.json. Each is verified separately by actual CLI tests.
