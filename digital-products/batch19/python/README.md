# Peedeefff | Batch 19 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read supplied CSV only, JSON to stdout. No authentication, accounts, payments, actual listings, real properties, guest records, newsletter content, URL fetches, external data or external actions. All fixtures are invented aliases. These are evidence review tools, not price recommendations, financial advice, guest-readiness or safety claims, email compliance or verification of real-world events. Use copied records; held rows require human review. A held result is not a completed reconciliation. Evidence timestamps and cutoff require explicit timezone; cutoff inclusive. Wholly blank input rows ignored, populated missing logical keys held. Headers exact names (additional columns ignored); UTF-8; IDs case-sensitive, all field edges trimmed. Quantities are declared integer count or minor currency units where relevant; task-seconds are aggregate descriptive arithmetic. Ratio strings rounded to six decimals; zero denominator null. Exit 2 means invalid input file/cutoff. Statuses are JSON; exit 0 does not imply all aligned. No automatic changes.

Run from this directory: `python -m unittest -v test_utilities.py`.

## Catalog Channel Variant Key Crosswalk

Manually declared required destination mapping key product/variant/channel/market, exact revision and observed listing plus variant aliases; observation timestamp must fall within explicit user-declared evidence_from through cutoff. One external tuple per channel/market and one mapping per expected master key. Same alias tuple in a different channel or market is independent. Known required key missing admin remains denominator. No barcode/lookup/scraping/account or listing actions.

Input columns:

- `catalog-channel-variant-key-crosswalk.required.csv`: `product variant channel market revision required baseline_admin evidence_from snapshot_at evidence`

- `catalog-channel-variant-key-crosswalk.observations.csv`: `product variant channel market revision listing_alias external_variant_alias observation_id observed_at evidence`

Example: `python catalog_channel_variant_key_crosswalk.py samples/catalog-channel-variant-key-crosswalk.required.csv samples/catalog-channel-variant-key-crosswalk.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/catalog-channel-variant-key-crosswalk.expected.json`. Workflow diagram: [SVG](diagrams/catalog-channel-variant-key-crosswalk.svg).

## Catalog Channel Price Snapshot Reconcile

Exact declared product/variant/channel/market/base-or-sale price key, master revision, user basis alias and currency. Expected and observed snapshot timestamps must equal the explicit cutoff, so earlier evidence is stale; nonnegative integer minor units incl zero. Code format three uppercase letters, exact same code, no lookup, FX/tax/fee/price recommendation or listing action.

Input columns:

- `catalog-channel-price-snapshot-reconcile.expected.csv`: `product variant channel market price_type revision currency basis expected_minor expectation_admin snapshot_at evidence`

- `catalog-channel-price-snapshot-reconcile.observations.csv`: `product variant channel market price_type revision currency basis observed_minor observation_id snapshot_at evidence`

Example: `python catalog_channel_price_snapshot_reconcile.py samples/catalog-channel-price-snapshot-reconcile.expected.csv samples/catalog-channel-price-snapshot-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/catalog-channel-price-snapshot-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/catalog-channel-price-snapshot-reconcile.svg).

## Rental Turnover Window Task Time Evidence

Declared completed review window with timezone-aware start/end, half-open task intervals (end at cutoff valid), separately recorded task evidence no earlier than end. Exact optional resource aliases; only same nonblank resource conflicts, blank resource means not checked. Task-seconds sum includes comparable recorded optional tasks, not elapsed window time, only when all required and no conflicts. No actual guest readiness, safety, booking, locations/people or cleaning instructions.

Input columns:

- `rental-turnover-window-task-time-evidence.windows.csv`: `property turnover revision window_start window_end window_admin snapshot_at evidence`

- `rental-turnover-window-task-time-evidence.tasks.csv`: `property turnover revision task required resource task_admin snapshot_at evidence`

- `rental-turnover-window-task-time-evidence.observations.csv`: `property turnover revision task resource start end observation_id recorded_at evidence`

Example: `python rental_turnover_window_task_time_evidence.py samples/rental-turnover-window-task-time-evidence.windows.csv samples/rental-turnover-window-task-time-evidence.tasks.csv samples/rental-turnover-window-task-time-evidence.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/rental-turnover-window-task-time-evidence.expected.json`. Workflow diagram: [SVG](diagrams/rental-turnover-window-task-time-evidence.svg).

## Rental Linen State Count Reconcile

Four manually declared mutually exclusive snapshot buckets: available_clean (recorded available state, not safety claim), in_use (recorded assigned/in use), away_laundry (recorded off-site state), withdrawn (recorded set aside but still included in declared total). Exact unit/version and snapshot time. Known declared snapshot has four expected buckets even if administrative header ID missing; unidentified/undeclared groups carry no invented denominator. Complete unique count set only, explicit zero valid; no procurement, laundering method, safety or guest-readiness inference, inventory actions.

Input columns:

- `rental-linen-state-count-reconcile.snapshots.csv`: `property snapshot revision linen_kind unit total_count snapshot_admin snapshot_at evidence`

- `rental-linen-state-count-reconcile.buckets.csv`: `property snapshot revision linen_kind unit bucket count bucket_admin snapshot_at evidence`

Example: `python rental_linen_state_count_reconcile.py samples/rental-linen-state-count-reconcile.snapshots.csv samples/rental-linen-state-count-reconcile.buckets.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/rental-linen-state-count-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/rental-linen-state-count-reconcile.svg).

## Newsletter Issue Block Order Evidence

Metadata only: exact versioned issue/block alias, role and integer positive ordinal; required key counts once if admin missing. Optional absent excluded from denominator, explicitly excluded block has no ordinal and no observed presence; duplicate ordinals (including competing unexpected records) held. No actual email body, URLs, recipients, sending or compliance claims.

Input columns:

- `newsletter-issue-block-order-evidence.required.csv`: `issue version block role ordinal requirement baseline_admin snapshot_at evidence`

- `newsletter-issue-block-order-evidence.observations.csv`: `issue version block role ordinal observation_id observed_at evidence`

Example: `python newsletter_issue_block_order_evidence.py samples/newsletter-issue-block-order-evidence.required.csv samples/newsletter-issue-block-order-evidence.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/newsletter-issue-block-order-evidence.expected.json`. Workflow diagram: [SVG](diagrams/newsletter-issue-block-order-evidence.svg).

## Newsletter Link Slot Destination Reconcile

Exact case-sensitive user-supplied target alias and purpose for versioned link slot. No link expected is excluded and only explicitly recorded no_link with empty target and purpose matches; absent no-link record remains unobserved, not inferred. No URL fetching, link-health testing, actual email content, recipient data, sending, tracking, credentials or outreach.

Input columns:

- `newsletter-link-slot-destination-reconcile.required.csv`: `issue version slot requirement target_alias purpose baseline_admin snapshot_at evidence`

- `newsletter-link-slot-destination-reconcile.observations.csv`: `issue version slot state target_alias purpose observation_id observed_at evidence`

Example: `python newsletter_link_slot_destination_reconcile.py samples/newsletter-link-slot-destination-reconcile.required.csv samples/newsletter-link-slot-destination-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/newsletter-link-slot-destination-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/newsletter-link-slot-destination-reconcile.svg).
