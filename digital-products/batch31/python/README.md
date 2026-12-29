# Peedeefff | Batch 31 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic fictional stitch metadata and supplied integer dimensions only. No actual chart patterns, protected color codes, cutting, purchase, technique, placement recommendations, color matching, real identities or external actions. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer millimetres, counts, cells, or doubled coordinates as specified; explicit zero accepted only for nonnegative fields and never inferred.  Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Stitch Fabric Count Asymmetric Margin Fit

Synthetic rectangular count metadata: exact integer conversion 25.4 mm/in, ceil per axis, add independently supplied margins, compare each axis. No pattern, cutting or fabric purchasing advice.

Input CSV columns:

- stitch-fabric-count-asymmetric-margin-fit.authorities.csv: scope version expected complete admin from_at observed_at evidence

- stitch-fabric-count-asymmetric-margin-fit.records.csv: scope version record_id admin observed_at evidence stitches_w stitches_h count over left right top bottom piece_w piece_h

Example: python stitch_fabric_count_asymmetric_margin_fit.py samples/stitch-fabric-count-asymmetric-margin-fit.authorities.csv samples/stitch-fabric-count-asymmetric-margin-fit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/stitch-fabric-count-asymmetric-margin-fit.expected.json. Workflow diagram: diagrams/stitch-fabric-count-asymmetric-margin-fit.svg.

## Stitch Two Project Color Deficit Rounding

Exactly two project aliases and two colors, millimetres only. Sum each color requirements, subtract its unreserved stock once, ceil separately by declared capacity. Pool diagnostic only when capacity equal; no order or pricing.

Input CSV columns:

- stitch-two-project-color-deficit-rounding.authorities.csv: scope version expected complete admin from_at observed_at evidence project_one project_two

- stitch-two-project-color-deficit-rounding.records.csv: scope version record_id admin observed_at evidence color project_one project_two need_one need_two unreserved_stock pack_capacity unit

Example: python stitch_two_project_color_deficit_rounding.py samples/stitch-two-project-color-deficit-rounding.authorities.csv samples/stitch-two-project-color-deficit-rounding.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/stitch-two-project-color-deficit-rounding.expected.json. Workflow diagram: diagrams/stitch-two-project-color-deficit-rounding.svg.

## Stitch Continuous Strand Remnant Bundle Capacity

Exactly three compatible single remnants, integer mm. Floor each separately into declared continuous-length segments, then bundles. Pooled result diagnostic only. No cutting technique, actual material advice or purchase.

Input CSV columns:

- stitch-continuous-strand-remnant-bundle-capacity.authorities.csv: scope version expected complete admin from_at observed_at evidence color strand_mm bundle_size requested_bundles

- stitch-continuous-strand-remnant-bundle-capacity.records.csv: scope version record_id admin observed_at evidence color unit length_mm

Example: python stitch_continuous_strand_remnant_bundle_capacity.py samples/stitch-continuous-strand-remnant-bundle-capacity.authorities.csv samples/stitch-continuous-strand-remnant-bundle-capacity.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/stitch-continuous-strand-remnant-bundle-capacity.expected.json. Workflow diagram: diagrams/stitch-continuous-strand-remnant-bundle-capacity.svg.

## Stitch Chart Page Rectangular Overlap Union

Two explicit inclusive rectangles within supplied chart dimensions. Actual integer union subtracts overlap once; independent claim match and full coverage separate. No chart/pattern content or page slicing.

Input CSV columns:

- stitch-chart-page-rectangular-overlap-union.authorities.csv: scope version expected complete admin from_at observed_at evidence chart_w chart_h claimed_union

- stitch-chart-page-rectangular-overlap-union.records.csv: scope version record_id admin observed_at evidence x1 y1 x2 y2

Example: python stitch_chart_page_rectangular_overlap_union.py samples/stitch-chart-page-rectangular-overlap-union.authorities.csv samples/stitch-chart-page-rectangular-overlap-union.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/stitch-chart-page-rectangular-overlap-union.expected.json. Workflow diagram: diagrams/stitch-chart-page-rectangular-overlap-union.svg.

## Stitch Chart Center Half Cell Parity

Doubled coordinate frame avoids fractional arithmetic; odd doubled coordinate is cell midpoint, even boundary. Exact center = (width,height), report signed doubled offsets and parity. No pattern or stitch coordinates beyond supplied metadata.

Input CSV columns:

- stitch-chart-center-half-cell-parity.authorities.csv: scope version expected complete admin from_at observed_at evidence

- stitch-chart-center-half-cell-parity.records.csv: scope version record_id admin observed_at evidence chart_w chart_h x2 y2

Example: python stitch_chart_center_half_cell_parity.py samples/stitch-chart-center-half-cell-parity.authorities.csv samples/stitch-chart-center-half-cell-parity.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/stitch-chart-center-half-cell-parity.expected.json. Workflow diagram: diagrams/stitch-chart-center-half-cell-parity.svg.

## Stitch Thread Lot Single Source Capacity

Two unique lot aliases, same explicitly supplied color/unit; compare either individual lot eligibility or aggregate based on explicit policy. No real color matching, purchase or selection.

Input CSV columns:

- stitch-thread-lot-single-source-capacity.authorities.csv: scope version expected complete admin from_at observed_at evidence color unit need_mm same_lot_required

- stitch-thread-lot-single-source-capacity.records.csv: scope version record_id admin observed_at evidence lot color unit unreserved_mm

Example: python stitch_thread_lot_single_source_capacity.py samples/stitch-thread-lot-single-source-capacity.authorities.csv samples/stitch-thread-lot-single-source-capacity.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/stitch-thread-lot-single-source-capacity.expected.json. Workflow diagram: diagrams/stitch-thread-lot-single-source-capacity.svg.
