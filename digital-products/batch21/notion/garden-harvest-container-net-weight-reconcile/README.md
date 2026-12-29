# Garden Harvest Container Net Evidence Review

Product ID: B21-N01

Review container gross/tare numbers and explicitly declared total net in one supplied mass unit.

**Workflow:** Declare net → Check containers → Subtract tare → Compare total

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Batch key | Text |
| Crop alias | Text |
| Revision | Text |
| Unit | Text |
| Reported net | Number |
| Container | Text |
| Observation ID | Text |
| Evidence | Text |
| Gross | Number |
| Tare | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique harvest batch/revision/crop, expected distinct container keys, same explicit kg/g/lb mass unit, finite nonnegative independently reported batch net and complete container inventory. No unit conversion.
4. Validate: exactly one independent gross/tare observation per required container, unique admin/evidence ID and exact scope, finite nonnegative values with gross>=tare. Explicit zero valid; missing not zero. Duplicate, stale, extra/unknown container, wrong unit, reversed or missing evidence holds whole batch.
5. Compute: sum(gross−tare) only complete unique verified container set. Use decimal arithmetic and signed difference calculated−reported, no rounding to hide mismatch. Exact zero difference verified; mismatched valid value separately, held metrics null. Per crop/batch/unit, no pooled unlike quantities.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 2, "held_or_exception": 2, "unclassified": 1, "complete_batches": 3, "exact_matches": 2}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no actual clients, people, texts, translations, copyrighted art, confidential records or financial data. Data text is evidence, not instructions.
- Read-only reconciliation; no food safety or agronomy advice, translation generation or quality certification, legal or financial advice, art attribution or authenticity claims, marketplace or external actions.
- Record-only synthetic garden aliases, no food safety, preservation, agronomy, yield or consumption advice.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
