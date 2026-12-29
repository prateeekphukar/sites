# Peedeefff | Batch 23 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read supplied CSV only and write JSON to stdout. All fixtures fabricated aliases. No actual media, audio, copyrighted timing, artwork, card catalogs, student/client records, external access, grading decisions, valuation or appraisals, trading, account actions. These are evidence-review records, not proof of real-world events. Evidence timestamps/cutoff require explicit timezone, cutoff inclusive. IDs case-sensitive after surrounding whitespace trim; all-whitespace rows ignored, populated missing logical key held. Explicit zero is recorded value, not blank; missing administrative alias on a known logical required key is held and stays denominator. Integer values bounded to 1,000,000,000; decimal points up to two places and bounded as declared. Ratios are strings rounded to six decimal places; zero denominator null. Invalid CSV structure/cutoff returns exit 2; held record status returns JSON and exit 0, not a success certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Video Ingest Media Card Clip Coverage

Synthetic media-card manifest metadata only. Exact shoot/card/revision/clip key, distinct capture alias and user-defined freshness through cutoff. Recorded copied/not_copied/failed separate from missing; required key denominator includes missing admin. No real paths/files/media/audio/video operations, backup or recovery claim.

Input CSV columns:

- video-ingest-media-card-clip-coverage.required.csv: shoot media_card revision clip required baseline_admin evidence_from snapshot_at evidence

- video-ingest-media-card-clip-coverage.observations.csv: shoot media_card revision clip ingest_state capture_id observed_at evidence

Example: python video_ingest_media_card_clip_coverage.py samples/video-ingest-media-card-clip-coverage.required.csv samples/video-ingest-media-card-clip-coverage.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/video-ingest-media-card-clip-coverage.expected.json. Workflow diagram: diagrams/video-ingest-media-card-clip-coverage.svg.

## Video Edit Source Range Duration Reconcile

Synthetic clip duration and distinct edit segment range metadata only. Half-open integer ms in/out inside source with positive length, zero in permitted. Compare independent reported duration only same revision and unique fresh evidence; no real media, copyrighted timings, editing, rendering or frame conversion.

Input CSV columns:

- video-edit-source-range-duration-reconcile.sources.csv: clip revision source_duration_ms source_admin evidence_from snapshot_at evidence

- video-edit-source-range-duration-reconcile.ranges.csv: clip revision segment in_ms out_ms range_admin observed_at evidence

- video-edit-source-range-duration-reconcile.reports.csv: clip revision segment reported_duration_ms report_id observed_at evidence

Example: python video_edit_source_range_duration_reconcile.py samples/video-edit-source-range-duration-reconcile.sources.csv samples/video-edit-source-range-duration-reconcile.ranges.csv samples/video-edit-source-range-duration-reconcile.reports.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/video-edit-source-range-duration-reconcile.expected.json. Workflow diagram: diagrams/video-edit-source-range-duration-reconcile.svg.

## Collectible Card Binder Pocket Occupancy Audit

Fictional collection/binder/layout coordinates, positive page and pocket bounds, numeric coordinate identity so 01 equals 1, exact expected copy alias and observed occupied/empty. A copy alias cannot occupy multiple pockets within one collection snapshot, even across binders. Empty explicitly recorded differs from missing. No real cards, catalogs, artwork, appraisal or market actions.

Input CSV columns:

- collectible-card-binder-pocket-occupancy-audit.binders.csv: collection binder revision pages pockets_per_page binder_admin evidence_from snapshot_at evidence

- collectible-card-binder-pocket-occupancy-audit.required.csv: collection binder revision page pocket copy_alias required pocket_admin snapshot_at evidence

- collectible-card-binder-pocket-occupancy-audit.observations.csv: collection binder revision page pocket state copy_alias observation_id observed_at evidence

Example: python collectible_card_binder_pocket_occupancy_audit.py samples/collectible-card-binder-pocket-occupancy-audit.binders.csv samples/collectible-card-binder-pocket-occupancy-audit.required.csv samples/collectible-card-binder-pocket-occupancy-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/collectible-card-binder-pocket-occupancy-audit.expected.json. Workflow diagram: diagrams/collectible-card-binder-pocket-occupancy-audit.svg.

## Collectible Card Set Variant Copy Coverage

Fictional set/base/variant alias matrix plain/variant_A/variant_B, positive target, exact revision and unique copy IDs across pairs/sets. Owned is only explicit owned state; zero owned must be explicitly affirmed and cannot conflict with recorded owned copies. Report coverage by required variant pair; held facts not counted as zero, optional excluded. No catalogs, names/art, valuation, authenticity, trading or shopping actions.

Input CSV columns:

- collectible-card-set-variant-copy-coverage.sets.csv: set_alias revision set_admin evidence_from snapshot_at evidence

- collectible-card-set-variant-copy-coverage.required.csv: set_alias revision base_card variant target_count required zero_owned_affirmed variant_admin snapshot_at evidence

- collectible-card-set-variant-copy-coverage.copies.csv: set_alias revision base_card variant copy_id ownership observed_at evidence

Example: python collectible_card_set_variant_copy_coverage.py samples/collectible-card-set-variant-copy-coverage.sets.csv samples/collectible-card-set-variant-copy-coverage.required.csv samples/collectible-card-set-variant-copy-coverage.copies.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/collectible-card-set-variant-copy-coverage.expected.json. Workflow diagram: diagrams/collectible-card-set-variant-copy-coverage.svg.

## Assessment Rubric Criterion Record Coverage

Invented practice exercise/rubric metadata only. Explicitly human-entered nonnegative points up to two decimal places, positive maxima, exact revision and evidence; zero score valid. Exempt allowed only explicitly, not scored distinct; required exemptions do not produce a total. Sum required recorded points and maxima only complete, optional excluded. No grade, ranking, pass/fail, model evaluation, real learner data or academic decision.

Input CSV columns:

- assessment-rubric-criterion-record-coverage.required.csv: exercise rubric_revision criterion required max_points exemption_allowed baseline_admin evidence_from snapshot_at evidence

- assessment-rubric-criterion-record-coverage.observations.csv: exercise rubric_revision criterion state score observation_id observed_at evidence

Example: python assessment_rubric_criterion_record_coverage.py samples/assessment-rubric-criterion-record-coverage.required.csv samples/assessment-rubric-criterion-record-coverage.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/assessment-rubric-criterion-record-coverage.expected.json. Workflow diagram: diagrams/assessment-rubric-criterion-record-coverage.svg.

## Gradebook Category Weight Allocation Audit

Invented course configuration metadata, not grades. Declared required category keys and expected/observed percentages 0–100.00, up to two decimal places converted exactly to integer basis points (100%=10,000). Required totals and signed gap only after full exact coverage, optional excluded, mismatch/unknown/stale held. No individual grades, weighting or grading-policy recommendations or decisions.

Input CSV columns:

- gradebook-category-weight-allocation-audit.required.csv: configuration revision category required expected_percent baseline_admin evidence_from snapshot_at evidence

- gradebook-category-weight-allocation-audit.observations.csv: configuration revision category observed_percent observation_id observed_at evidence

Example: python gradebook_category_weight_allocation_audit.py samples/gradebook-category-weight-allocation-audit.required.csv samples/gradebook-category-weight-allocation-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/gradebook-category-weight-allocation-audit.expected.json. Workflow diagram: diagrams/gradebook-category-weight-allocation-audit.svg.

Local QA: eight unittest methods passed, six exact actual CLI fixtures, 12 malformed-input/cutoff cases and 45 targeted actual CLI mutations.
