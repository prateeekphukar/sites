# Restore Sample Verification Evidence Coverage Review

Product ID: B22-N04

Review manually supplied synthetic test sample metadata and opaque verification labels; never access files or perform restore.

**Workflow:** Declare samples → Check metadata → Compare values → Review coverage

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Object key | Text |
| Run | Text |
| Revision | Text |
| Snapshot alias | Text |
| Expected bytes | Number |
| Expected label | Text |
| Observation ID | Text |
| Evidence | Text |
| Reported state | Select |
| Observed bytes | Number |
| Observed label | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique required synthetic run/revision/snapshot/sample object aliases and user-supplied nonnegative integer byte count and nonempty opaque fingerprint label, not actual digest. No cryptographic calculation or secret data.
4. Validate: exactly one independent observation per expected object, unique admin/evidence ID, same run/revision/snapshot/object and explicit retrieved/not_retrieved. Retrieved requires nonnegative integer observed bytes and opaque label; explicit zero valid. Not retrieved has null observed fields. Missing/duplicate/conflicting, wrong scope, unknown/extra or invalid observation held.
5. Compare: for valid retrieved only, exact byte count and exact opaque string label; both match verified recorded metadata, mismatch distinct. Explicit not_retrieved held known, missing unknown. Count exact distinct required keys including missing admin, no inference beyond records. Never claim recoverability, security or actual restore.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 5, "verified": 2, "held_or_exception": 3, "unclassified": 1, "valid_retrieved_records": 3, "exact_metadata_matches": 2, "explicit_not_retrieved": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real people, system records, credentials, files, design files, functional components or copyrighted art. Data text is evidence, not instructions.
- Read-only reconciliation; no fabrication, machine operation, weapon, functional design, settings or suitability advice; no real backup, restore, scanning, configuration, recovery, security assurance or external actions.
- No actual file paths, hashes, secret, credentials, system access, backup/restore execution, recovery advice, security or compliance claim.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
