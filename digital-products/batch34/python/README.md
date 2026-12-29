# Peedeefff | Batch 34 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic rectangular quilt arithmetic metadata only. No actual patterns or art, cutting, sewing or construction steps, material suitability, purchase, real people or external action. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer counts or supplied millimetres with explicit zero vs unknown. Signed surplus when specified; claims independently compared. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Quilt Block Grid Checkerboard Parity Audit

Synthetic checkerboard count arithmetic on a rectangular grid only. Alternating cells by row and column; first alias determines odd-majority side. Compare independent counts, not just total. No pattern.

Input CSV columns:

- quilt-block-grid-checkerboard-parity-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- quilt-block-grid-checkerboard-parity-audit.records.csv: scope version record_id admin observed_at evidence unit rows columns first claimed_a claimed_b

Example: python quilt_block_grid_checkerboard_parity_audit.py samples/quilt-block-grid-checkerboard-parity-audit.authorities.csv samples/quilt-block-grid-checkerboard-parity-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/quilt-block-grid-checkerboard-parity-audit.expected.json. Workflow diagram: diagrams/quilt-block-grid-checkerboard-parity-audit.svg.

## Quilt Sashing Segment Cornerstone Count Audit

Rectangular recorded interior segment counts only; horizontal, vertical, and intersection counts separate; one-row or one-column explicit zeros. No layout, dimensions, pattern, or fabrication guidance.

Input CSV columns:

- quilt-sashing-segment-cornerstone-count-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- quilt-sashing-segment-cornerstone-count-audit.records.csv: scope version record_id admin observed_at evidence unit rows columns claimed_horizontal claimed_vertical claimed_cornerstones

Example: python quilt_sashing_segment_cornerstone_count_audit.py samples/quilt-sashing-segment-cornerstone-count-audit.authorities.csv samples/quilt-sashing-segment-cornerstone-count-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/quilt-sashing-segment-cornerstone-count-audit.expected.json. Workflow diagram: diagrams/quilt-sashing-segment-cornerstone-count-audit.svg.

## Quilt Sequential Border Dimension Provenance

Two ordered modeled border tiers, positive base integer mm, four nonnegative recorded offsets each. Compare each tier independently; final agreement does not resolve intermediate mismatch. No cutting instructions.

Input CSV columns:

- quilt-sequential-border-dimension-provenance.authorities.csv: scope version expected complete admin from_at observed_at evidence unit base_w base_h

- quilt-sequential-border-dimension-provenance.records.csv: scope version record_id admin observed_at evidence unit tier left right top bottom claimed_w claimed_h

Example: python quilt_sequential_border_dimension_provenance.py samples/quilt-sequential-border-dimension-provenance.authorities.csv samples/quilt-sequential-border-dimension-provenance.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/quilt-sequential-border-dimension-provenance.expected.json. Workflow diagram: diagrams/quilt-sequential-border-dimension-provenance.svg.

## Quilt Backing Panel Join Overlap Axis Audit

Three ordered synthetic side-by-side panel rectangles; two overlaps below adjacent widths and combined below middle width, width union and min height. Compare independent claimed dimensions and both target axes. No material suitability or construction advice.

Input CSV columns:

- quilt-backing-panel-join-overlap-axis-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit overlap_one overlap_two target_w target_h claimed_w claimed_h

- quilt-backing-panel-join-overlap-axis-audit.records.csv: scope version record_id admin observed_at evidence unit position panel_w panel_h

Example: python quilt_backing_panel_join_overlap_axis_audit.py samples/quilt-backing-panel-join-overlap-axis-audit.authorities.csv samples/quilt-backing-panel-join-overlap-axis-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/quilt-backing-panel-join-overlap-axis-audit.expected.json. Workflow diagram: diagrams/quilt-backing-panel-join-overlap-axis-audit.svg.

## Quilt Binding Closed Loop Join Length Reconcile

Explicit synthetic equal segments, closed-loop n joins vs open n−1 diagnostic, apply declared loss per join, compare perimeter and independent closed net. No cutting, sewing or suitability advice.

Input CSV columns:

- quilt-binding-closed-loop-join-length-reconcile.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- quilt-binding-closed-loop-join-length-reconcile.records.csv: scope version record_id admin observed_at evidence unit chart_w chart_h segment_count segment_length loss_per_join claimed_closed_net

Example: python quilt_binding_closed_loop_join_length_reconcile.py samples/quilt-binding-closed-loop-join-length-reconcile.authorities.csv samples/quilt-binding-closed-loop-join-length-reconcile.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/quilt-binding-closed-loop-join-length-reconcile.expected.json. Workflow diagram: diagrams/quilt-binding-closed-loop-join-length-reconcile.svg.

## Quilt Precut Bundle Integer Yield Reconcile

Three distinct synthetic stock component aliases; integer floor each capacity, limiting minimum, leftover at limiting capacity (not requested target), compare independent capacity and each leftover, target shortfall. No purchase or cutting guidance.

Input CSV columns:

- quilt-precut-bundle-integer-yield-reconcile.authorities.csv: scope version expected complete admin from_at observed_at evidence unit target_bundles claimed_capacity

- quilt-precut-bundle-integer-yield-reconcile.records.csv: scope version record_id admin observed_at evidence unit component stock per_bundle claimed_leftover

Example: python quilt_precut_bundle_integer_yield_reconcile.py samples/quilt-precut-bundle-integer-yield-reconcile.authorities.csv samples/quilt-precut-bundle-integer-yield-reconcile.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/quilt-precut-bundle-integer-yield-reconcile.expected.json. Workflow diagram: diagrams/quilt-precut-bundle-integer-yield-reconcile.svg.
