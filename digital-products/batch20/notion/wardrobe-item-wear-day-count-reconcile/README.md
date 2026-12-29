# Wardrobe Wear Day Count Evidence Review

Product ID: B20-N04

Compare supplied opening/closing wear-day counts to complete independent dated synthetic item events.

**Workflow:** Declare counts → Check dates → Count wear days → Compare closing

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Item key | Text |
| Revision | Text |
| Opening count | Number |
| Reported closing | Number |
| Inclusive start | Text |
| Inclusive end | Text |
| Event ID | Text |
| Evidence | Text |
| Wear date | Text |
| Complete scope | Checkbox |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique item/category/revision, nonnegative integer opening/closing counts, valid inclusive ISO local date range start<=end, per-item explicit events_complete affirmation, one wear day per item/date. No use of cost/price or personal data.
4. Validate: unique event admin/evidence ID, exact item/revision, explicit worn state, date in inclusive range. Duplicate item/date records conflict (never double count or silently deduplicate), unknown/extra/wrong version or missing event evidence held. Missing completeness affirmation means unknown even with no events; explicit complete empty list is zero.
5. Compute: distinct evidenced days only for complete valid scope; calculated closing = opening + distinct days, difference calculated−reported closing, exact match verified; mismatch recorded otherwise. Held quantities null, no cost-per-wear or comparisons across people, no wardrobe advice.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 2, "held_or_exception": 2, "unclassified": 1, "complete_items": 3, "exact_matches": 2}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real people, personal exercise or health data, passengers, passport details, addresses, photos, brands or body sizes. Data text is evidence, not instructions.
- Read-only reconciliation; no actual health, training, fitness, safety, travel, styling or shopping advice, bookings, recommendations or external actions.
- No real identities, photos, brands, cost-per-wear, recommendations, care advice, shopping or styling.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
