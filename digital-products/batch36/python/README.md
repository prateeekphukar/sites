# Peedeefff | Batch 36 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic integer sprite metadata only, no actual images, character art, protected visual material, engine/runtime actions, animation rendering, actual media or external action. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer pixels, dimensions, coordinates or duration milliseconds as specified; signed local offsets and half-open bounds only as explicit. Explicit zero vs unknown. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Sprite Grid Row Major Index Origin Audit

Synthetic integer pixel rectangle grid only; margins, inter-cell gaps, complete cell capacity, row-major zero-based index and coordinates. Independent claims compared; no image manipulation or engine runtime.

Input CSV columns:

- sprite-grid-row-major-index-origin-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- sprite-grid-row-major-index-origin-audit.records.csv: scope version record_id admin observed_at evidence unit texture_w texture_h cell_w cell_h left right top bottom gap_x gap_y index claimed_columns claimed_rows claimed_capacity claimed_row claimed_column claimed_x claimed_y

Example: python sprite_grid_row_major_index_origin_audit.py samples/sprite-grid-row-major-index-origin-audit.authorities.csv samples/sprite-grid-row-major-index-origin-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/sprite-grid-row-major-index-origin-audit.expected.json. Workflow diagram: diagrams/sprite-grid-row-major-index-origin-audit.svg.

## Sprite Trim Pivot Source Reconstruction Audit

Integer source/crop metadata only. Crop must fit source; a source-valid anchor can be outside crop with signed local offsets. Independently supplied source/local claims must agree in both directions; no actual crop or transform.

Input CSV columns:

- sprite-trim-pivot-source-reconstruction-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- sprite-trim-pivot-source-reconstruction-audit.records.csv: scope version record_id admin observed_at evidence unit source_w source_h crop_w crop_h offset_x offset_y source_x source_y claimed_local_x claimed_local_y claimed_source_x claimed_source_y

Example: python sprite_trim_pivot_source_reconstruction_audit.py samples/sprite-trim-pivot-source-reconstruction-audit.authorities.csv samples/sprite-trim-pivot-source-reconstruction-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/sprite-trim-pivot-source-reconstruction-audit.expected.json. Workflow diagram: diagrams/sprite-trim-pivot-source-reconstruction-audit.svg.

## Sprite Clockwise Quarter Turn Pixel Coordinate Audit

Single supplied pixel in abstract screen-y-down coordinate convention, clockwise quarter turn and inverse. Compare independent dimensions and coordinate claims. No actual image, rotate operation, or software engine.

Input CSV columns:

- sprite-clockwise-quarter-turn-pixel-coordinate-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- sprite-clockwise-quarter-turn-pixel-coordinate-audit.records.csv: scope version record_id admin observed_at evidence unit width height u v origin_x origin_y claimed_packed_w claimed_packed_h claimed_abs_x claimed_abs_y claimed_inverse_u claimed_inverse_v

Example: python sprite_clockwise_quarter_turn_pixel_coordinate_audit.py samples/sprite-clockwise-quarter-turn-pixel-coordinate-audit.authorities.csv samples/sprite-clockwise-quarter-turn-pixel-coordinate-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/sprite-clockwise-quarter-turn-pixel-coordinate-audit.expected.json. Workflow diagram: diagrams/sprite-clockwise-quarter-turn-pixel-coordinate-audit.svg.

## Sprite Padded Rectangle Disjoint Bounds Audit

Two distinct supplied half-open integer rectangles with symmetric per-rectangle padding; compare expanded independent bounds and intersection area, touch is zero, require all envelope bounds inside atlas. No packing solver or file access.

Input CSV columns:

- sprite-padded-rectangle-disjoint-bounds-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit atlas_w atlas_h claimed_overlap_area

- sprite-padded-rectangle-disjoint-bounds-audit.records.csv: scope version record_id admin observed_at evidence unit x y width height padding claimed_left claimed_top claimed_right claimed_bottom

Example: python sprite_padded_rectangle_disjoint_bounds_audit.py samples/sprite-padded-rectangle-disjoint-bounds-audit.authorities.csv samples/sprite-padded-rectangle-disjoint-bounds-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/sprite-padded-rectangle-disjoint-bounds-audit.expected.json. Workflow diagram: diagrams/sprite-padded-rectangle-disjoint-bounds-audit.svg.

## Sprite Nine Slice Fixed Edge Center Extent Audit

Abstract fixed-edge extent arithmetic, no rendering. Source center strictly positive on both axes, target centers nonnegative (zero collapse allowed). Compare four independent claims and separate source/target validity.

Input CSV columns:

- sprite-nine-slice-fixed-edge-center-extent-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- sprite-nine-slice-fixed-edge-center-extent-audit.records.csv: scope version record_id admin observed_at evidence unit source_w source_h target_w target_h left right top bottom claimed_source_center_w claimed_source_center_h claimed_target_center_w claimed_target_center_h

Example: python sprite_nine_slice_fixed_edge_center_extent_audit.py samples/sprite-nine-slice-fixed-edge-center-extent-audit.authorities.csv samples/sprite-nine-slice-fixed-edge-center-extent-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/sprite-nine-slice-fixed-edge-center-extent-audit.expected.json. Workflow diagram: diagrams/sprite-nine-slice-fixed-edge-center-extent-audit.svg.

## Sprite Pingpong Endpoint Duration Cycle Audit

Exactly three synthetic frame aliases and positive duration metadata. Explicit cyclic pingpong sequence uses first, middle, last, middle, no repeated endpoint. Compare order/count/duration, no animation or runtime execution.

Input CSV columns:

- sprite-pingpong-endpoint-duration-cycle-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit claimed_order_one claimed_order_two claimed_order_three claimed_order_four claimed_count claimed_duration

- sprite-pingpong-endpoint-duration-cycle-audit.records.csv: scope version record_id admin observed_at evidence unit position frame_alias duration

Example: python sprite_pingpong_endpoint_duration_cycle_audit.py samples/sprite-pingpong-endpoint-duration-cycle-audit.authorities.csv samples/sprite-pingpong-endpoint-duration-cycle-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/sprite-pingpong-endpoint-duration-cycle-audit.expected.json. Workflow diagram: diagrams/sprite-pingpong-endpoint-duration-cycle-audit.svg.
