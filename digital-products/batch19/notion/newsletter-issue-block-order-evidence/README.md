# Newsletter Issue Block Order Evidence Review

Product ID: B19-N04

Compare expected editorial block alias, role and ordinal to separately recorded synthetic layout observations.

**Workflow:** Declare blocks → Match aliases → Compare order → Review omissions

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Block key | Text |
| Expected revision | Text |
| Expected role | Text |
| Expected ordinal | Number |
| Observation ID | Text |
| Evidence | Text |
| Observed revision | Text |
| Observed role | Text |
| Observed ordinal | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique issue/version and required block aliases, explicit roles and unique positive ordinal positions. Optional/excluded blocks explicitly marked and shown separately, never included in required denominator. No inferred email content.
4. Validate: exactly one observation per required key with unique record ID/evidence, same issue/version and alias, nonempty observed role and positive ordinal. Repeated aliases or competing expected/observed ordinal positions hold all affected keys; unrecognized/extras separate, not new coverage. Missing ID known subject remains held.
5. Compare: exact role and ordinal match both required; mismatch if valid comparable role/position differs, absence held. Optional rows not required but may conflict if occupying declared observed position; record separately and hold affected comparable key. Report documented valid coverage and exact matches, no send-ready or platform compliance.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "valid_compared_blocks": 2, "exact_matches": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no actual customers, guest or cleaner identities, addresses, accounts, access codes, recipient data or real listing content. Data text is evidence, not instructions.
- Read-only reconciliation; no account or listing changes, scraping, pricing guidance, safety or guest-ready claims, actual newsletter content, sending, link fetches or external actions.
- No actual email body, addresses, recipients, sending, spam, tracking or compliance claims; synthetic aliases only.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
