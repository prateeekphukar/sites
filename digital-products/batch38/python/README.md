# Peedeefff | Batch 38 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic parcel record arithmetic only; no real carrier rates, fees, rules, eligibility, shipment, disputes, measurement, packing recommendations or external action. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer millimetres, grams or explicitly supplied unit; exact products and sums. Missing values never zero; held structural errors blank results, valid mismatches retain derived arithmetic. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Parcel Outer Axis Grid Volume Claim Audit

Synthetic positive recorded millimetre axes only. Round each to declared grid ceiling before product; compare three independent cubic-mm claims. No carrier packaging advice, actual measurement or logistics action.

Input CSV columns:

- parcel-outer-axis-grid-volume-claim-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- parcel-outer-axis-grid-volume-claim-audit.records.csv: scope version record_id admin observed_at evidence unit axis_a axis_b axis_c step claimed_raw_volume claimed_grid_volume claimed_delta

Example: python parcel_outer_axis_grid_volume_claim_audit.py samples/parcel-outer-axis-grid-volume-claim-audit.authorities.csv samples/parcel-outer-axis-grid-volume-claim-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/parcel-outer-axis-grid-volume-claim-audit.expected.json. Workflow diagram: diagrams/parcel-outer-axis-grid-volume-claim-audit.svg.

## Parcel Piece Vs Group Max Claim Audit

Two distinct synthetic observation aliases, same supplied unit, compare sum of individual maxima vs maximum of sums and gap. No rate, fee or carrier rule, no actual shipment.

Input CSV columns:

- parcel-piece-vs-group-max-claim-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit claimed_piece claimed_group claimed_gap

- parcel-piece-vs-group-max-claim-audit.records.csv: scope version record_id admin observed_at evidence unit parcel actual proxy

Example: python parcel_piece_vs_group_max_claim_audit.py samples/parcel-piece-vs-group-max-claim-audit.authorities.csv samples/parcel-piece-vs-group-max-claim-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/parcel-piece-vs-group-max-claim-audit.expected.json. Workflow diagram: diagrams/parcel-piece-vs-group-max-claim-audit.svg.

## Parcel Sorted Axis Length Girth Audit

Three synthetic positive axis integers; determine longest independent of label, twice sum of remaining axes, and total. Compare all independent claims. No real parcel thresholds, shipping advice or actual carrier rules.

Input CSV columns:

- parcel-sorted-axis-length-girth-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- parcel-sorted-axis-length-girth-audit.records.csv: scope version record_id admin observed_at evidence unit axis_a axis_b axis_c claimed_longest claimed_girth claimed_total

Example: python parcel_sorted_axis_length_girth_audit.py samples/parcel-sorted-axis-length-girth-audit.authorities.csv samples/parcel-sorted-axis-length-girth-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/parcel-sorted-axis-length-girth-audit.expected.json. Workflow diagram: diagrams/parcel-sorted-axis-length-girth-audit.svg.

## Parcel Volume Interval Threshold Audit

Inclusive synthetic positive axis bounds and supplied cubic-mm threshold. Derive product extrema and exact classification; equality belongs at-or-above; compare all claims. No actual carrier thresholds, fees or eligibility.

Input CSV columns:

- parcel-volume-interval-threshold-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit threshold claimed_min claimed_max claimed_class

- parcel-volume-interval-threshold-audit.records.csv: scope version record_id admin observed_at evidence unit low_a high_a low_b high_b low_c high_c

Example: python parcel_volume_interval_threshold_audit.py samples/parcel-volume-interval-threshold-audit.authorities.csv samples/parcel-volume-interval-threshold-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/parcel-volume-interval-threshold-audit.expected.json. Workflow diagram: diagrams/parcel-volume-interval-threshold-audit.svg.

## Parcel Parent Child Gross Aggregation Audit

Two distinct parent and four uniquely evidenced child records, exactly two children per parent. Validate child totals within own parent, derive residuals and diagnose mixed double-count. No actual parcel handling or packing.

Input CSV columns:

- parcel-parent-child-gross-aggregation-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit parent_a parent_b claimed_residual_a claimed_residual_b claimed_parent_total claimed_mixed_total claimed_double_count

- parcel-parent-child-gross-aggregation-audit.records.csv: scope version record_id admin observed_at evidence unit item role parent_link mass

Example: python parcel_parent_child_gross_aggregation_audit.py samples/parcel-parent-child-gross-aggregation-audit.authorities.csv samples/parcel-parent-child-gross-aggregation-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/parcel-parent-child-gross-aggregation-audit.expected.json. Workflow diagram: diagrams/parcel-parent-child-gross-aggregation-audit.svg.

## Parcel Sorted Snapshot Axis Delta Audit

Two distinct independently evidenced synthetic parcel snapshots and same scope/version/unit mm; sort triples before positional absolute deltas; compare each delta, maximum and declared tolerance flag. No actual measure, dispute or shipment.

Input CSV columns:

- parcel-sorted-snapshot-axis-delta-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit snapshot_a snapshot_b tolerance claimed_delta_a claimed_delta_b claimed_delta_c claimed_max claimed_within

- parcel-sorted-snapshot-axis-delta-audit.records.csv: scope version record_id admin observed_at evidence unit snapshot axis_a axis_b axis_c

Example: python parcel_sorted_snapshot_axis_delta_audit.py samples/parcel-sorted-snapshot-axis-delta-audit.authorities.csv samples/parcel-sorted-snapshot-axis-delta-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/parcel-sorted-snapshot-axis-delta-audit.expected.json. Workflow diagram: diagrams/parcel-sorted-snapshot-axis-delta-audit.svg.
