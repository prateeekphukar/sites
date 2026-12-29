# Peedeefff | Batch 25 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Fabricated aliases only. No manuscript text/title, author/customer/presenter identities, actual submissions, publishing, payments, judging, real private records, sensory standards or actual coffee preparation/quality/health/safety advice. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after surrounding whitespace trim; wholly blank rows ignored, populated missing logical key held. Known required logical key missing administrative evidence remains denominator. Explicit zero is not blank. Numeric counts 0..1,000,000,000 unless positive required. Scores are invented ordinal integers 0–10 only. Ratios and mean are decimal strings rounded to six places; zero denominator null. Invalid CSV structure/cutoff returns exit 2, held statuses JSON exit 0; no real-world verification or success certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Manuscript Chapter Revision Word Count Reconcile

Synthetic manuscript project/draft revision and unique chapter+positive sequence keys; independently entered nonnegative whole planned and actual word counts. Zero valid, no text parsing or counting. Whole project totals only affirmed complete inventory and declared count, exact fresh evidence. No manuscript text/title, personal data, target advice, editing or publishing.

Input CSV columns:

- manuscript-chapter-revision-word-count-reconcile.projects.csv: project revision complete_inventory expected_chapters project_admin evidence_from snapshot_at evidence

- manuscript-chapter-revision-word-count-reconcile.required.csv: project revision chapter sequence planned_words chapter_admin snapshot_at evidence

- manuscript-chapter-revision-word-count-reconcile.observations.csv: project revision chapter sequence actual_words observation_id observed_at evidence

Example: python manuscript_chapter_revision_word_count_reconcile.py samples/manuscript-chapter-revision-word-count-reconcile.projects.csv samples/manuscript-chapter-revision-word-count-reconcile.required.csv samples/manuscript-chapter-revision-word-count-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/manuscript-chapter-revision-word-count-reconcile.expected.json. Workflow diagram: diagrams/manuscript-chapter-revision-word-count-reconcile.svg.

## Manuscript Cross Reference Target Coverage Audit

Fictional occurrence and target aliases only, declared figure/table/section and target version; exact unique valid target inventory. Multiple distinct occurrences may resolve to same target. Duplicate target IDs, orphan/mismatch and stale evidence held, no text/number inference, bibliographic advice or manuscript access.

Input CSV columns:

- manuscript-cross-reference-target-coverage-audit.targets.csv: project revision target_id target_type target_revision target_admin snapshot_at evidence

- manuscript-cross-reference-target-coverage-audit.required.csv: project revision occurrence expected_target_id expected_target_type expected_target_revision required baseline_admin evidence_from snapshot_at evidence

- manuscript-cross-reference-target-coverage-audit.observations.csv: project revision occurrence resolved_target_id resolved_target_type resolved_target_revision observation_id observed_at evidence

Example: python manuscript_cross_reference_target_coverage_audit.py samples/manuscript-cross-reference-target-coverage-audit.targets.csv samples/manuscript-cross-reference-target-coverage-audit.required.csv samples/manuscript-cross-reference-target-coverage-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/manuscript-cross-reference-target-coverage-audit.expected.json. Workflow diagram: diagrams/manuscript-cross-reference-target-coverage-audit.svg.

## Conference Abstract Version Decision Evidence Reconcile

Synthetic event/track/abstract current revision inventory. Accepted or declined requires a distinct receipt alias; pending has explicitly no final receipt and is separate from missing. Record coverage is documentary, not an acceptance or eligibility judgment; final receipt count separate. Same abstract alias cannot compete across tracks within one event. No actual submissions, judging, policy, identities or messaging.

Input CSV columns:

- conference-abstract-version-decision-evidence-reconcile.required.csv: event track abstract current_revision abstract_admin evidence_from snapshot_at evidence

- conference-abstract-version-decision-evidence-reconcile.observations.csv: event track abstract observed_revision decision receipt_alias observation_id observed_at evidence

Example: python conference_abstract_version_decision_evidence_reconcile.py samples/conference-abstract-version-decision-evidence-reconcile.required.csv samples/conference-abstract-version-decision-evidence-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/conference-abstract-version-decision-evidence-reconcile.expected.json. Workflow diagram: diagrams/conference-abstract-version-decision-evidence-reconcile.svg.

## Conference Poster Board Session Assignment Audit

Synthetic board/session records only. Exact layout, slot, poster and current accepted abstract revision plus independently recorded accepted decision receipt AND final poster asset version linked to that abstract revision required before confirmation. The assignment is not evidence of acceptance or asset revision. Reused identical decision/asset references across distinct sessions allowed; conflicting evidence IDs or role collisions held. Pending/declined, absent receipt/evidence, stale abstract/asset versions or wrong scope held even when board and poster match. Explicit withdrawn/unassigned never confirm; missing admin retains required denominator. No actual judgment, submissions, venue advice, identities, media files or external action.

Input CSV columns:

- conference-poster-board-session-assignment-audit.required.csv: event layout_revision session board_slot poster_alias abstract_alias accepted_abstract_revision final_asset_revision capacity board_admin evidence_from snapshot_at evidence

- conference-poster-board-session-assignment-audit.observations.csv: event layout_revision session board_slot poster_alias state decision_event decision_abstract decision_revision decision_state decision_receipt asset_event asset_poster asset_revision asset_abstract asset_abstract_revision asset_evidence observation_id observed_at evidence

Example: python conference_poster_board_session_assignment_audit.py samples/conference-poster-board-session-assignment-audit.required.csv samples/conference-poster-board-session-assignment-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/conference-poster-board-session-assignment-audit.expected.json. Workflow diagram: diagrams/conference-poster-board-session-assignment-audit.svg.

## Coffee Blind Sample Code Reveal Reconcile

Fictional blind-code/sample aliases only, one-to-one within each exact session/key-version/round. Independently evidenced seal timestamp and common round-close, individual blind-entry timestamp/evidence and reveal timestamp/evidence, all strict UTC ISO. Sequence seal <= entry <= close <= reveal <= recorded observation <= cutoff; equality valid. A shared seal may support codes in its own round, conflicting seal claims or cross-phase evidence reuse held. Explicit unrevealed requires closed round and valid seal/entry, blank reveal alias/time/evidence, plus independent recorded state. Missing, stale or premature evidence holds even if exact code/alias matches. Separate rounds may reuse sample aliases. No actual reveal, sensory quality, preparation, health/safety or external actions.

Input CSV columns:

- coffee-blind-sample-code-reveal-reconcile.required.csv: session key_version round blind_code sample_alias code_admin evidence_from snapshot_at evidence seal_evidence_id seal_at round_close_at

- coffee-blind-sample-code-reveal-reconcile.observations.csv: session key_version round blind_code reveal_state revealed_alias observation_id observed_at evidence blind_entry_at blind_entry_evidence_id reveal_at reveal_evidence_id

Example: python coffee_blind_sample_code_reveal_reconcile.py samples/coffee-blind-sample-code-reveal-reconcile.required.csv samples/coffee-blind-sample-code-reveal-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/coffee-blind-sample-code-reveal-reconcile.expected.json. Workflow diagram: diagrams/coffee-blind-sample-code-reveal-reconcile.svg.

## Coffee Replicate Score Record Coverage Audit

Fictional session/rubric/sample and declared distinct replicate key with exact reviewer alias (aliases not people). The user-defined integer 0–10 record scale is not a coffee industry standard. Full affirmed inventory count and all exact evidence required for arithmetic mean; zero valid, blank invalid. No quality judgment, ranking, sensory recommendations, coffee preparation, health/safety or actual tasting records.

Input CSV columns:

- coffee-replicate-score-record-coverage-audit.sessions.csv: session rubric_version sample_alias expected_replicates complete_inventory sample_admin evidence_from snapshot_at evidence

- coffee-replicate-score-record-coverage-audit.required.csv: session rubric_version sample_alias replicate reviewer_alias replicate_admin snapshot_at evidence

- coffee-replicate-score-record-coverage-audit.observations.csv: session rubric_version sample_alias replicate reviewer_alias score observation_id observed_at evidence

Example: python coffee_replicate_score_record_coverage_audit.py samples/coffee-replicate-score-record-coverage-audit.sessions.csv samples/coffee-replicate-score-record-coverage-audit.required.csv samples/coffee-replicate-score-record-coverage-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/coffee-replicate-score-record-coverage-audit.expected.json. Workflow diagram: diagrams/coffee-replicate-score-record-coverage-audit.svg.


**Local QA:** Eight unittest methods passed, including six actual exact CLI examples, 12 malformed/cutoff checks and 75 targeted actual CLI mutations.
