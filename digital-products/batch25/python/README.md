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

Synthetic event/layout/session/board slot and poster alias, explicit capacity exactly one. Exact observation links planned poster alias even for unassigned/withdrawn; only confirmed counts. Poster exclusivity within session and separate-session reuse allowed. No physical layout, floorplan, site/crowd/safety advice, actual assignment, communications or presenter data.

Input CSV columns:

- conference-poster-board-session-assignment-audit.required.csv: event layout_revision session board_slot poster_alias capacity board_admin evidence_from snapshot_at evidence

- conference-poster-board-session-assignment-audit.observations.csv: event layout_revision session board_slot poster_alias state observation_id observed_at evidence

Example: python conference_poster_board_session_assignment_audit.py samples/conference-poster-board-session-assignment-audit.required.csv samples/conference-poster-board-session-assignment-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/conference-poster-board-session-assignment-audit.expected.json. Workflow diagram: diagrams/conference-poster-board-session-assignment-audit.svg.

## Coffee Blind Sample Code Reveal Reconcile

Fictional session/key-version/round/code and sample aliases only. One code→one sample and one sample per round in expected and revealed records; distinct rounds independent. Explicit unrevealed with absent alias differs from missing. Exact version and fresh evidence, no actual reveal action, coffee preparation, sensory quality, health/safety or recommendations.

Input CSV columns:

- coffee-blind-sample-code-reveal-reconcile.required.csv: session key_version round blind_code sample_alias code_admin evidence_from snapshot_at evidence

- coffee-blind-sample-code-reveal-reconcile.observations.csv: session key_version round blind_code reveal_state revealed_alias observation_id observed_at evidence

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


**Local QA:** Eight unittest methods passed, including six actual exact CLI examples, 12 malformed/cutoff checks and 51 targeted actual CLI mutations.
