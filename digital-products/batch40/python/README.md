# Peedeefff | Batch 40 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic geometry metadata only; no actual printing or cutting, machine settings, calibration, artwork, procurement, pricing, real people, or external action. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer dimensions, coordinates, counts and supplied tolerance. Exact integer geometry, explicit zero vs unknown. Held structural errors blank results; valid mismatches retain derived arithmetic. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Label Mixed Orientation Row Strip Bound Audit

Synthetic bounded integer strip-count model, abstract row orientations and uniform gap. Cap each orientation at six rows, enumerate normal row count and derive rotated rows, tie lowest normal count. Compare supplied claims, not an actual cutting layout or optimizer.

Input CSV columns:

- label-mixed-orientation-row-strip-bound-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- label-mixed-orientation-row-strip-bound-audit.records.csv: scope version record_id admin observed_at evidence unit W H width height gap claimed_normal claimed_rotated claimed_i claimed_j claimed_total

Example: python label_mixed_orientation_row_strip_bound_audit.py samples/label-mixed-orientation-row-strip-bound-audit.authorities.csv samples/label-mixed-orientation-row-strip-bound-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/label-mixed-orientation-row-strip-bound-audit.expected.json. Workflow diagram: diagrams/label-mixed-orientation-row-strip-bound-audit.svg.

## Label Staggered Circle Pitch Clearance Count Audit

Synthetic abstract staggered circle-count record, check horizontal, adjacent-row diagonal and same-offset two-row clearance by integer squares; compare alternating row counts. No actual label printing, cutting, layout recommendation or machinery.

Input CSV columns:

- label-staggered-circle-pitch-clearance-count-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- label-staggered-circle-pitch-clearance-count-audit.records.csv: scope version record_id admin observed_at evidence unit W H diameter gap horizontal_pitch vertical_pitch offset claimed_a claimed_b claimed_rows claimed_total

Example: python label_staggered_circle_pitch_clearance_count_audit.py samples/label-staggered-circle-pitch-clearance-count-audit.authorities.csv samples/label-staggered-circle-pitch-clearance-count-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/label-staggered-circle-pitch-clearance-count-audit.expected.json. Workflow diagram: diagrams/label-staggered-circle-pitch-clearance-count-audit.svg.

## Label Two Axis Reference Scale Anisotropy Audit

Two distinct synthetic axis reference records with independent evidence; exact cross multiplication for ratio difference vs declared bps tolerance, floor ratios displayed only. No calibration, print settings, machine adjustment, or actual measurement advice.

Input CSV columns:

- label-two-axis-reference-scale-anisotropy-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit tolerance_bps claimed_x_bps claimed_y_bps claimed_cross claimed_denominator claimed_within

- label-two-axis-reference-scale-anisotropy-audit.records.csv: scope version record_id admin observed_at evidence unit axis reference target observed

Example: python label_two_axis_reference_scale_anisotropy_audit.py samples/label-two-axis-reference-scale-anisotropy-audit.authorities.csv samples/label-two-axis-reference-scale-anisotropy-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/label-two-axis-reference-scale-anisotropy-audit.expected.json. Workflow diagram: diagrams/label-two-axis-reference-scale-anisotropy-audit.svg.

## Label Two Rectangle Overlap Union Area Audit

Two distinct synthetic half-open rectangle records, exact intersection dimensions and area, union and uncovered frame area. Compare supplied claims, touch counts zero area, no actual artwork, printing, or cutting.

Input CSV columns:

- label-two-rectangle-overlap-union-area-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit W H claimed_iw claimed_ih claimed_overlap claimed_union claimed_uncovered

- label-two-rectangle-overlap-union-area-audit.records.csv: scope version record_id admin observed_at evidence unit rect x0 y0 x1 y1

Example: python label_two_rectangle_overlap_union_area_audit.py samples/label-two-rectangle-overlap-union-area-audit.authorities.csv samples/label-two-rectangle-overlap-union-area-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/label-two-rectangle-overlap-union-area-audit.expected.json. Workflow diagram: diagrams/label-two-rectangle-overlap-union-area-audit.svg.

## Label Two Anchor Translation Consistency Audit

Two distinct independently evidenced synthetic anchor pairs, inclusive coordinate frame, distinct source and observed points. Compare signed translation vectors and maximum difference against tolerance, not just offset magnitudes. No machine settings or calibration advice.

Input CSV columns:

- label-two-anchor-translation-consistency-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit W H anchor_a anchor_b tolerance claimed_dx_a claimed_dy_a claimed_dx_b claimed_dy_b claimed_max claimed_within

- label-two-anchor-translation-consistency-audit.records.csv: scope version record_id admin observed_at evidence unit anchor source_x source_y observed_x observed_y

Example: python label_two_anchor_translation_consistency_audit.py samples/label-two-anchor-translation-consistency-audit.authorities.csv samples/label-two-anchor-translation-consistency-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/label-two-anchor-translation-consistency-audit.expected.json. Workflow diagram: diagrams/label-two-anchor-translation-consistency-audit.svg.

## Label Clockwise Quarter Turn Rectangle Coordinate Audit

Two distinct source and claimed observed rectangle records, declared top-left y-down clockwise quarter-turn convention. Transform abstract half-open rectangle coordinates exactly and compare all six values, not just swapped dimensions. No artwork, rendering, actual rotation or machinery.

Input CSV columns:

- label-clockwise-quarter-turn-rectangle-coordinate-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit convention source_alias observed_alias

- label-clockwise-quarter-turn-rectangle-coordinate-audit.records.csv: scope version record_id admin observed_at evidence unit rect role frame_w frame_h x y width height

Example: python label_clockwise_quarter_turn_rectangle_coordinate_audit.py samples/label-clockwise-quarter-turn-rectangle-coordinate-audit.authorities.csv samples/label-clockwise-quarter-turn-rectangle-coordinate-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/label-clockwise-quarter-turn-rectangle-coordinate-audit.expected.json. Workflow diagram: diagrams/label-clockwise-quarter-turn-rectangle-coordinate-audit.svg.
