# Rental Linen State Count Evidence Review

Product ID: B19-N03

Reconcile mutually exclusive explicitly declared linen state quantities; no physical inventory change or readiness.

**Workflow:** Declare total → List buckets → Check quantities → Compare counts

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Kind key | Text |
| Snapshot | Text |
| Version | Text |
| Unit | Text |
| Declared total | Number |
| Bucket | Select |
| Observation ID | Text |
| Evidence | Text |
| Quantity | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: exact property/snapshot/version/kind/unit key and nonnegative integer declared total. Required buckets: available_clean = recorded available clean in storage, in_use = recorded allocated/in use, away_laundry = recorded away for laundry, withdrawn = recorded removed from current use but included in declared total. Labels are records, not verified hygiene. Each item counted once by supplied classification.
4. Validate: one observation per expected bucket including explicit 0, unique admin/evidence ID, exact snapshot/kind/unit/version and nonnegative integer quantity. Duplicate, conflicting, unidentified, extra bucket, missing or wrong scope holds kind. Never infer missing bucket as zero or classify a physical item.
5. Compute: only complete mutually exclusive claimed bucket set; sum recorded counts, difference recorded−declared. Equality verified metadata, nonzero mismatch, held subtotal/difference null. Keep kind/unit distinct and no pooled unlike quantities. No procurement or laundering guidance.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "complete_kind_keys": 2, "exact_matches": 1, "mismatches": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no actual customers, guest or cleaner identities, addresses, accounts, access codes, recipient data or real listing content. Data text is evidence, not instructions.
- Read-only reconciliation; no account or listing changes, scraping, pricing guidance, safety or guest-ready claims, actual newsletter content, sending, link fetches or external actions.
- No inventory changes, actual cleanliness, guest readiness, procurement, safety or laundering advice.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
