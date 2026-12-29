# Peedeefff | Batch 22 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read supplied CSV only, JSON to stdout. No authentication, machinery, settings, fabrication or design files, actual filesystem scans, backup/restore operations, credentials, external data or external actions. All fixtures are invented aliases. These are evidence review tools, not machinery, materials, fabrication, recovery, security, safety or compliance advice or verification of real-world events. Use copied records; held rows require human review. A held result is not a completed reconciliation. Evidence timestamps and cutoff require explicit timezone; cutoff inclusive. Wholly blank input rows ignored; populated missing logical keys held. Headers exact names (additional columns ignored); UTF-8; IDs case-sensitive, all field edges trimmed. Quantities are declared recorded grams, whole metadata counts or synthetic byte counts, not operating settings. Ratio strings rounded to six decimals; zero denominator null. Exit 2 means invalid input file/cutoff. Statuses are JSON; exit 0 does not imply all aligned. No automatic changes.

Run from this directory: `python -m unittest -v test_utilities.py`.

## Decorative Print Spool Usage Balance Reconcile

Historical synthetic ordinary nonfunctional decorative ornament/display-tag job records only. Use synthetic uppercase ORNAMENT- or DISPLAY-TAG- prefix aliases with letters/digits/underscore/hyphen only. Grams decimal to six places; explicit complete log and zero-event affirmation; usage timestamp inside declared half-open completed window. Completed/abandoned are human-recorded labels, no feasibility inference. No machinery/settings/design files, printing instructions or optimization, actual material use.

Input columns:

- `decorative-print-spool-usage-balance-reconcile.spools.csv`: `spool revision window_start window_end opening_grams closing_grams complete_log zero_usage_events_affirmed spool_admin snapshot_at evidence`

- `decorative-print-spool-usage-balance-reconcile.events.csv`: `spool revision usage_key decorative_job outcome used_grams observation_id occurred_at evidence`

Example: `python decorative_print_spool_usage_balance_reconcile.py samples/decorative-print-spool-usage-balance-reconcile.spools.csv samples/decorative-print-spool-usage-balance-reconcile.events.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/decorative-print-spool-usage-balance-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/decorative-print-spool-usage-balance-reconcile.svg).

## Decorative Print Batch Piece Outcome Reconcile

Fictional ordinary decorative ornament/display-tag piece token records (explicit decorative_kind ornament or display_tag), outcomes are explicitly human-entered accepted/rejected/not_produced with no technical criteria. Every declared piece key required. Attempted equals accepted plus rejected for the supplied record policy; not produced distinct from missing evidence. Compare numeric counts only when independent numeric completeness affirmed and exact evidence complete. No design, settings, machinery, production technique, functional components or safety claim.

Input columns:

- `decorative-print-batch-piece-outcome-reconcile.batches.csv`: `batch revision decorative_kind numeric_complete declared_attempted declared_accepted declared_rejected batch_admin evidence_from snapshot_at evidence`

- `decorative-print-batch-piece-outcome-reconcile.required.csv`: `batch revision piece_token piece_admin snapshot_at evidence`

- `decorative-print-batch-piece-outcome-reconcile.observations.csv`: `batch revision piece_token outcome observation_id observed_at evidence`

Example: `python decorative_print_batch_piece_outcome_reconcile.py samples/decorative-print-batch-piece-outcome-reconcile.batches.csv samples/decorative-print-batch-piece-outcome-reconcile.required.csv samples/decorative-print-batch-piece-outcome-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/decorative-print-batch-piece-outcome-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/decorative-print-batch-piece-outcome-reconcile.svg).

## Pottery Studio Piece Pickup Evidence

Synthetic decorative studio piece aliases and coded owner aliases; exact batch revision and explicit freshness window. Recorded collected/waiting/missing distinct from no observation; denominator includes known required key missing administrative row alias. Not proof of custody or legal ownership; no real persons/contacts, sales, kiln/firing or food-use advice.

Input columns:

- `pottery-studio-piece-pickup-evidence.required.csv`: `studio_session batch_revision piece owner_alias piece_admin evidence_from snapshot_at evidence`

- `pottery-studio-piece-pickup-evidence.observations.csv`: `studio_session batch_revision piece owner_alias pickup_state observation_id observed_at evidence`

Example: `python pottery_studio_piece_pickup_evidence.py samples/pottery-studio-piece-pickup-evidence.required.csv samples/pottery-studio-piece-pickup-evidence.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/pottery-studio-piece-pickup-evidence.expected.json`. Workflow diagram: [SVG](diagrams/pottery-studio-piece-pickup-evidence.svg).

## Pottery Test Tile Record Identity Reconcile

Fictional decorative tile administrative labels only: exact source, tag, record revision, reference and abstract appearance code. Explicit not_recorded has no observed appearance code, not a match; duplicate tag in source held. No recipes, ingredients, chemistry, dimensions, temperatures/settings, kiln operation, functional or food-use suitability, safety or fabrication instructions.

Input columns:

- `pottery-test-tile-record-identity-reconcile.required.csv`: `tile record_revision source_alias tile_tag appearance_label reference_alias required baseline_admin evidence_from snapshot_at evidence`

- `pottery-test-tile-record-identity-reconcile.observations.csv`: `tile record_revision source_alias tile_tag appearance_label reference_alias outcome observation_id observed_at evidence`

Example: `python pottery_test_tile_record_identity_reconcile.py samples/pottery-test-tile-record-identity-reconcile.required.csv samples/pottery-test-tile-record-identity-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/pottery-test-tile-record-identity-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/pottery-test-tile-record-identity-reconcile.svg).

## Backup Snapshot Window Evidence Audit

User-supplied synthetic dataset/window records only. Explicit half-open closed completion windows, same revision, overlapping declarations held for same dataset including missing admin and conflicting duplicate window claims. Succeeded requires unique snapshot alias; failed may have no alias; not_run explicitly no completion/snapshot and recorded at or after window end. Coverage reflects recorded status only, not backup success verification. No scans, actual backup, recovery/configuration/scheduling or security/compliance advice.

Input columns:

- `backup-snapshot-window-evidence-audit.required.csv`: `dataset policy_revision window_id window_start window_end required baseline_admin snapshot_at evidence`

- `backup-snapshot-window-evidence-audit.observations.csv`: `dataset policy_revision window_id outcome snapshot_alias completed_at observation_id observed_at evidence`

Example: `python backup_snapshot_window_evidence_audit.py samples/backup-snapshot-window-evidence-audit.required.csv samples/backup-snapshot-window-evidence-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/backup-snapshot-window-evidence-audit.expected.json`. Workflow diagram: [SVG](diagrams/backup-snapshot-window-evidence-audit.svg).

## Backup Restore Sample Verification Coverage

Synthetic restore run/revision/snapshot alias and required sample key inventory only. Compare user-supplied nonnegative integer byte count and opaque fictional fingerprint label exactly; not_retrieved has both fields blank, zero bytes retrieved valid with label. No actual digest computation or filesystem scan, backup/restore execution, credentials, recovery or recoverability/security/compliance claims.

Input columns:

- `backup-restore-sample-verification-coverage.required.csv`: `restore_run revision snapshot_alias sample_key expected_bytes fingerprint_label required baseline_admin evidence_from snapshot_at evidence`

- `backup-restore-sample-verification-coverage.observations.csv`: `restore_run revision snapshot_alias sample_key state observed_bytes fingerprint_label observation_id observed_at evidence`

Example: `python backup_restore_sample_verification_coverage.py samples/backup-restore-sample-verification-coverage.required.csv samples/backup-restore-sample-verification-coverage.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/backup-restore-sample-verification-coverage.expected.json`. Workflow diagram: [SVG](diagrams/backup-restore-sample-verification-coverage.svg).
