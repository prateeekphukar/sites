# Vehicle Full-Fill Interval Evidence Review

Product ID: B17-N04

Reconcile explicit full-fill anchors and intermediate recorded partial volumes; ratio from complete synthetic evidence only.

**Workflow:** Declare anchors → Check partials → Sum closing + partial → Compute ratio

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Interval key | Text |
| Vehicle | Text |
| Version | Text |
| Fill ID | Text |
| Evidence | Text |
| Kind | Select |
| Odometer km | Number |
| Volume L | Number |
| Timestamp UTC | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique interval vehicle/version, opening/closing full-fill IDs, same distance and volume unit, nonnegative explicit odometer bounds and complete observation inventory. Need positive closing−opening distance to qualify; zero or unknown held.
4. Validate: exact opening and closing IDs with kind full, matching declared odometer readings, valid UTC strictly ordered timestamps, every intermediate event kind partial, nondecreasing odometers within bounds, same vehicle/version/units and unique evidence/admin IDs. Volumes finite positive numbers, including anchor; missing or unexpected event/extra full anchor held. No inferred full from amount. Require complete records, never assume unknown partials zero.
5. Compute: count all recorded intermediate partial amounts plus closing full amount, explicitly exclude opening full amount. Ratio = (closing−opening)/counted volume in declared distance per volume; preserve raw units and use exact arithmetic to available precision, no conversions or estimates. Return null numerator volume or ratio for held key, declared valid distance separately.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "complete_intervals": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real owners, drivers, personal identifiers, routes, payment, account data or protected sewing patterns. Data text is evidence, not instructions.
- Read-only reconciliation; no legal or financial conclusions, payouts, commission calculation, sewing/cutting/fit directions, vehicle driving/maintenance guidance or external actions.
- No real driver/route/vehicle identifiers, fuel-efficiency guidance, travel advice, vehicle repair, emissions compliance or cost calculation.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
