# Peedeefff | Batch 26 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic aliases only, no real persons/records, DNA/kinship, identity/title/ownership inference, access, conservation, archive handling, actual searching/renumbering, truth or legal claims. Explicit timezone timestamps and cutoff; IDs case-sensitive after surrounding whitespace trim; wholly blank rows ignored, populated missing logical key held. Known required denominator preserved if admin missing; no missing equals zero. Accession numbers and ordinal slots 1..50; fictional years 1800..2100 inclusive, requested span <=50. Ratios strings rounded to six places, zero denominator null. Invalid CSV structure/cutoff returns exit 2; held status JSON exit 0 is not proof of success.

Run from this directory: python -m unittest -v test_utilities.py.

## Archive Accession Range Disposition Coverage

Synthetic register/version and inclusive bounded sequence 1..50. Exact independently recorded interval evidence and issued/reserved/voided labels. Expand each valid bounded interval across its numbers; union count counts once, exactly-one coverage separate, zero gap or multiple overlap even same state. Invalid ranges excluded and held. Missing admin preserves known numeric range without inferred gaps. No allocation, accessioning, renumbering, legal/ownership or archive handling actions.

Input CSV columns:

- archive-accession-range-disposition-coverage.registers.csv: register revision range_start range_end register_admin evidence_from snapshot_at evidence

- archive-accession-range-disposition-coverage.intervals.csv: register revision record_id interval_start interval_end state recorded_at evidence

Example: python archive_accession_range_disposition_coverage.py samples/archive-accession-range-disposition-coverage.registers.csv samples/archive-accession-range-disposition-coverage.intervals.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/archive-accession-range-disposition-coverage.expected.json. Workflow diagram: diagrams/archive-accession-range-disposition-coverage.svg.

## Archive Multipart Parent Ordinal Coverage

Fictional accession/version and parent inventory, 1..50 required ordinal slots per parent. Exactly one fresh observation per canonical parent/ordinal, one part alias within accession/revision even across parents. Duplicate ordinal can leave a missing ordinal despite equal observation count. Unknown parent, excess slot, invalid evidence and missing admin held; explicit known count retained. No real object, ownership, accessioning or archive handling.

Input CSV columns:

- archive-multipart-parent-ordinal-coverage.parents.csv: accession revision parent required_part_count parent_admin evidence_from snapshot_at evidence

- archive-multipart-parent-ordinal-coverage.observations.csv: accession revision parent ordinal part_alias observation_id observed_at evidence

Example: python archive_multipart_parent_ordinal_coverage.py samples/archive-multipart-parent-ordinal-coverage.parents.csv samples/archive-multipart-parent-ordinal-coverage.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/archive-multipart-parent-ordinal-coverage.expected.json. Workflow diagram: diagrams/archive-multipart-parent-ordinal-coverage.svg.

## Archive Finding Aid Folder Version Crosswalk

Synthetic stable folder/location aliases only. Distinct old/new versions, exact old and new series/box/positive slot, unique new slot scoped collection/version. Explicit unchanged current state requires no fabricated move; moved requires separately evidenced exact prior and new version/location even if final location is correct. No actual renumbering, archival handling, access/retention or ownership claim.

Input CSV columns:

- archive-finding-aid-folder-version-crosswalk.folders.csv: collection folder old_version new_version old_series old_box old_slot new_series new_box new_slot transition_state folder_admin evidence_from snapshot_at evidence

- archive-finding-aid-folder-version-crosswalk.current.csv: collection folder version series box slot state observation_id observed_at evidence

- archive-finding-aid-folder-version-crosswalk.moves.csv: collection folder move_id old_version old_series old_box old_slot new_version new_series new_box new_slot observed_at evidence

Example: python archive_finding_aid_folder_version_crosswalk.py samples/archive-finding-aid-folder-version-crosswalk.folders.csv samples/archive-finding-aid-folder-version-crosswalk.current.csv samples/archive-finding-aid-folder-version-crosswalk.moves.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/archive-finding-aid-folder-version-crosswalk.expected.json. Workflow diagram: diagrams/archive-finding-aid-folder-version-crosswalk.svg.

## Genealogy Source Root Lineage Audit

Fictional question/root/citation aliases and locator aliases only. Unique documented root inventory and distinct citation IDs. ROOT exact locator; DERIVATIVE explicit independent lineage evidence ID; multiple citations of same root count one documented root, never truth or independent origin proof. No genealogy identity/kinship inference, DNA, real records/search or legal claims.

Input CSV columns:

- genealogy-source-root-lineage-audit.questions.csv: question minimum_distinct_roots question_admin evidence_from snapshot_at evidence

- genealogy-source-root-lineage-audit.roots.csv: question root_alias root_locator root_admin snapshot_at evidence

- genealogy-source-root-lineage-audit.citations.csv: question citation_id root_alias kind locator lineage_evidence citation_admin observed_at evidence

Example: python genealogy_source_root_lineage_audit.py samples/genealogy-source-root-lineage-audit.questions.csv samples/genealogy-source-root-lineage-audit.roots.csv samples/genealogy-source-root-lineage-audit.citations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/genealogy-source-root-lineage-audit.expected.json. Workflow diagram: diagrams/genealogy-source-root-lineage-audit.svg.

## Genealogy Search Window Union Coverage

Synthetic question/collection/query variant and inclusive fictional years 1800..2100, span at most 50. Expand each valid completed FOUND/NO_RESULT attempt and count distinct covered years once; inaccessible-only and no valid attempt separate gaps. Overlap diagnostic not double counted. Invalid/outside attempts excluded and held; variants never pooled. No actual searching, absence inference, identity or genealogical conclusions.

Input CSV columns:

- genealogy-search-window-union-coverage.windows.csv: question collection query_variant start_year end_year window_admin evidence_from snapshot_at evidence

- genealogy-search-window-union-coverage.attempts.csv: question collection query_variant attempt_id receipt_id searched_start searched_end outcome observed_at evidence

Example: python genealogy_search_window_union_coverage.py samples/genealogy-search-window-union-coverage.windows.csv samples/genealogy-search-window-union-coverage.attempts.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/genealogy-search-window-union-coverage.expected.json. Workflow diagram: diagrams/genealogy-search-window-union-coverage.svg.

## Genealogy Assertion Variant Review Evidence

Synthetic question/field revision and exact assertion/value/root/locator aliases. REVIEWED requires distinct final receipt; OPEN has explicit no final receipt. Valid observed records grouped by distinct value alias, not number of assertions; declared variants shown separately (including held known aliases) and never counted as verified. Conflict remains even if all required reviewed; missing and wrong link held, no selected truth, identity/kinship or real record inference.

Input CSV columns:

- genealogy-assertion-variant-review-evidence.required.csv: question field revision assertion_id value_alias root_alias locator assertion_admin evidence_from snapshot_at evidence

- genealogy-assertion-variant-review-evidence.observations.csv: question field revision assertion_id value_alias root_alias locator state review_receipt observation_id observed_at evidence

Example: python genealogy_assertion_variant_review_evidence.py samples/genealogy-assertion-variant-review-evidence.required.csv samples/genealogy-assertion-variant-review-evidence.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/genealogy-assertion-variant-review-evidence.expected.json. Workflow diagram: diagrams/genealogy-assertion-variant-review-evidence.svg.
