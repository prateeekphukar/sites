# Catalog Channel Variant Crosswalk Review

Product ID: B19-N01

Audit declared master variant mapping coverage and exact channel/market external identifiers only.

**Workflow:** Declare keys → Map exact IDs → Check collisions → Review coverage

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Required key | Text |
| Master product | Text |
| Master variant | Text |
| Channel | Text |
| Market | Text |
| Version | Text |
| Observation ID | Text |
| Evidence | Text |
| Listing alias | Text |
| External variant | Text |
| UTC at | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: authoritative unique master product+variant/channel/market logical keys, explicit revision, evidence validity window and complete required destinations. Listing IDs may be shared by distinct variants; external mapping is tuple channel/market/listing/variant. Exact string values only; no barcode inference.
4. Validate: exactly one observation per key, unique record ID/evidence, nonempty external listing and variant, matching master/channel/market/version, ISO UTC evidence within supplied inclusive window. Missing, stale, duplicate, wrong revision held; unlinked external rows separate unclassified.
5. Cross-check: one-to-one external tuple in same channel/market, competing claims hold every affected logical key. The same external alias in another channel or market does not conflict. Missing admin on known required key remains denominator; verified coverage unique logical keys only, not external row count.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 5, "verified": 1, "held_or_exception": 4, "unclassified": 1, "competing_keys": 2, "verified_mappings": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no actual customers, guest or cleaner identities, addresses, accounts, access codes, recipient data or real listing content. Data text is evidence, not instructions.
- Read-only reconciliation; no account or listing changes, scraping, pricing guidance, safety or guest-ready claims, actual newsletter content, sending, link fetches or external actions.
- Synthetic aliases only: no brand, barcode generation, scrape, publication, account access or update.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
