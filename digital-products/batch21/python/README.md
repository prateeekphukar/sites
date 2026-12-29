# Peedeefff | Batch 21 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read supplied CSV only, JSON to stdout. No authentication, actual clients, personal data, art, actual translation, copyrighted materials, external data or external actions. All fixtures are invented aliases. These are evidence review tools, not agricultural, food safety, linguistic, pricing, legal or artistic advice or verification of real-world events. Use copied records; held rows require human review. A held result is not a completed reconciliation. Evidence timestamps and cutoff require explicit timezone; cutoff inclusive. Wholly blank input rows ignored; populated missing logical keys held. Headers exact names (additional columns ignored); UTF-8; IDs case-sensitive, all field edges trimmed. Quantities are declared count or mass units where relevant; no unit conversion. Decimal quantities up to six places. Ratio strings rounded to six decimals; zero denominator null. Exit 2 means invalid input file/cutoff. Statuses are JSON; exit 0 does not imply all aligned. No automatic changes.

Run from this directory: `python -m unittest -v test_utilities.py`.

## Garden Harvest Container Net Weight Reconcile

Synthetic versioned harvest batch and declared expected container keys. Exact same crop and kg/g/lb, no conversion. Gross and tare nonnegative decimal, gross >= tare, zero difference valid. Sum only complete unique evidence; no agronomy, food safety, yield predictions or actual harvesting actions. Explicit user-declared evidence_from through cutoff bounds observation freshness.

Input columns:

- `garden-harvest-container-net-weight-reconcile.batches.csv`: `batch revision crop mass_unit reported_net batch_admin evidence_from snapshot_at evidence`

- `garden-harvest-container-net-weight-reconcile.required.csv`: `batch revision crop mass_unit container container_admin snapshot_at evidence`

- `garden-harvest-container-net-weight-reconcile.observations.csv`: `batch revision crop mass_unit container gross tare observation_id observed_at evidence`

Example: `python garden_harvest_container_net_weight_reconcile.py samples/garden-harvest-container-net-weight-reconcile.batches.csv samples/garden-harvest-container-net-weight-reconcile.required.csv samples/garden-harvest-container-net-weight-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/garden-harvest-container-net-weight-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/garden-harvest-container-net-weight-reconcile.svg).

## Garden Harvest Disposition Quantity Reconcile

Synthetic same-unit harvest disposition evidence. Count is whole; mass kg/g/lb decimals exact. Explicit completeness and zero-event affirmation, distinct record IDs and retained/shared/recorded_loss/other labels. Explicit evidence_from through cutoff bounds freshness. Only complete evidence produces allocated and difference; negative difference is an over-allocation discrepancy, not valid negative remaining stock. No food preservation, safety, agricultural or inventory action.

Input columns:

- `garden-harvest-disposition-quantity-reconcile.batches.csv`: `batch revision crop unit harvested_total complete_log zero_events_affirmed batch_admin evidence_from snapshot_at evidence`

- `garden-harvest-disposition-quantity-reconcile.dispositions.csv`: `batch revision crop unit disposition_key category amount observation_id observed_at evidence`

Example: `python garden_harvest_disposition_quantity_reconcile.py samples/garden-harvest-disposition-quantity-reconcile.batches.csv samples/garden-harvest-disposition-quantity-reconcile.dispositions.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/garden-harvest-disposition-quantity-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/garden-harvest-disposition-quantity-reconcile.svg).

## Translation Word Count Category Total Reconcile

One synthetic report ID per job/document, same revision/language aliases and explicitly declared complete mutually exclusive subset of new/exact/fuzzy/repetition/other categories. Nonnegative whole observed word counts including zero, unknown/extra/duplicate/mismatch held. Sum only complete, no document text, translation, linguistic accuracy, pricing or actual client data. Explicit user-declared evidence_from through cutoff bounds observation freshness.

Input columns:

- `translation-word-count-category-total-reconcile.reports.csv`: `job document revision source_lang target_lang report_id reported_total complete_categories report_admin evidence_from snapshot_at evidence`

- `translation-word-count-category-total-reconcile.required.csv`: `job document revision source_lang target_lang report_id category category_admin snapshot_at evidence`

- `translation-word-count-category-total-reconcile.observations.csv`: `job document revision source_lang target_lang report_id category word_count observation_id observed_at evidence`

Example: `python translation_word_count_category_total_reconcile.py samples/translation-word-count-category-total-reconcile.reports.csv samples/translation-word-count-category-total-reconcile.required.csv samples/translation-word-count-category-total-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/translation-word-count-category-total-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/translation-word-count-category-total-reconcile.svg).

## Translation Glossary Required Term Review Coverage

Synthetic required term alias inventory, exact document/glossary revisions and language pair aliases, explicit evidence freshness lower bound through cutoff. Recorded mismatch counts reviewed but not approved; not_reviewed records state without counting review; missing distinct. Coverage is recorded review, not linguistic accuracy, quality certification or translation; all_aligned requires approved matches for observed required terms, not just completed reviews. No actual terms or personal data.

Input columns:

- `translation-glossary-required-term-review-coverage.required.csv`: `job document_revision glossary_revision source_lang target_lang term_key required baseline_admin evidence_from snapshot_at evidence`

- `translation-glossary-required-term-review-coverage.observations.csv`: `job document_revision glossary_revision source_lang target_lang term_key outcome review_id observed_at evidence`

Example: `python translation_glossary_required_term_review_coverage.py samples/translation-glossary-required-term-review-coverage.required.csv samples/translation-glossary-required-term-review-coverage.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/translation-glossary-required-term-review-coverage.expected.json`. Workflow diagram: [SVG](diagrams/translation-glossary-required-term-review-coverage.svg).

## Art Commission Stage Version Sequence Audit

Fictional commission/item/revision metadata only. Explicit unique stage position and required status; accepted observation only counts if every earlier required stage had strictly earlier accepted evidence and valid sequence. Optional excluded from denominator; missing admin known position remains held. No creative works, actual approvals, artistic quality, legal rights, marketplace or communications.

Input columns:

- `art-commission-stage-version-sequence-audit.required.csv`: `commission item revision stage position required baseline_admin evidence_from snapshot_at evidence`

- `art-commission-stage-version-sequence-audit.observations.csv`: `commission item revision stage state observation_id observed_at evidence`

Example: `python art_commission_stage_version_sequence_audit.py samples/art-commission-stage-version-sequence-audit.required.csv samples/art-commission-stage-version-sequence-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/art-commission-stage-version-sequence-audit.expected.json`. Workflow diagram: [SVG](diagrams/art-commission-stage-version-sequence-audit.svg).

## Art Edition Number Delivery Audit

Fictional numbered edition record metadata. Positive declared edition size, explicit expected reserved/delivered logical number keys; normalized integer identity catches 01 vs 1; observed void distinct from missing. Expected out-of-range known numeric key stays denominator held, malformed number key makes denominator uncertain. No authenticity, valuation, rights, copying, art or publication claims. Explicit user-declared evidence_from through cutoff bounds observation freshness.

Input columns:

- `art-edition-number-delivery-audit.editions.csv`: `edition revision edition_size edition_admin evidence_from snapshot_at evidence`

- `art-edition-number-delivery-audit.required.csv`: `edition revision number_key intended_state number_admin snapshot_at evidence`

- `art-edition-number-delivery-audit.observations.csv`: `edition revision number_key observed_state issue_id observed_at evidence`

Example: `python art_edition_number_delivery_audit.py samples/art-edition-number-delivery-audit.editions.csv samples/art-edition-number-delivery-audit.required.csv samples/art-edition-number-delivery-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/art-edition-number-delivery-audit.expected.json`. Workflow diagram: [SVG](diagrams/art-edition-number-delivery-audit.svg).
