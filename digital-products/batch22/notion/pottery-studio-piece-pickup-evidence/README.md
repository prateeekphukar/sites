# Pottery Studio Piece Pickup Evidence Review

Product ID: B22-N02

Review fictional finished decorative piece aliases and exact coded owner pickup state metadata only.

**Workflow:** Declare pieces → Match owner code → Check pickup state → Review exceptions

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Piece key | Text |
| Session | Text |
| Batch alias | Text |
| Revision | Text |
| Expected owner code | Text |
| Observed owner code | Text |
| Observation ID | Text |
| Evidence | Text |
| Recorded pickup state | Select |
| UTC at | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique studio session/batch/revision/finished decorative piece keys and expected coded owner alias, explicit evidence UTC validity range. No personal identity, release authority or actual custody inference.
4. Validate: exactly one independent pickup observation per expected piece, unique admin/evidence ID, matching session/batch/revision/piece/owner, explicit collected/waiting/missing and timestamp within allowed range. Wrong owner, duplicated/stale, unknown, extra/missing or unlinked evidence held.
5. Compare: valid collected record verified record only; waiting and missing known distinct held states; absent/invalid state null. Count valid observed states and collected distinctly, known expected key with missing admin retained denominator. No actual release, contacts, legal ownership or studio operation.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 5, "verified": 1, "held_or_exception": 4, "unclassified": 1, "valid_pickup_records": 2, "recorded_collected": 1, "recorded_waiting": 1, "recorded_missing": 0}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real people, system records, credentials, files, design files, functional components or copyrighted art. Data text is evidence, not instructions.
- Read-only reconciliation; no fabrication, machine operation, weapon, functional design, settings or suitability advice; no real backup, restore, scanning, configuration, recovery, security assurance or external actions.
- No real people, ownership or custody assurances, kiln/firing/glaze/food safety advice or pickup action.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
