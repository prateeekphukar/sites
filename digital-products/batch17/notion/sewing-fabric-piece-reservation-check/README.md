# Sewing Fabric Reservation Check Review

Product ID: B17-N02

Compare recorded rectangular piece length reserves and independent width requirements; no cutting advice or fit guarantee.

**Workflow:** Declare fabric → List reserves → Compare width → Review length

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Piece key | Text |
| Version | Text |
| Unit | Text |
| Available length | Number |
| Available width | Number |
| Reservation ID | Text |
| Evidence | Text |
| Reserved length | Number |
| Required width | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique available piece alias/version with integer positive length and width, explicit same unit cm or mm. No density, area or packing assumptions.
4. Validate: distinct reservation ID and evidence, exact piece/version/unit, positive integer requested length and width. Duplicate or conflicting reservation, missing ID/quantity, unsupported unit or version hold the entire piece. Complete explicit inventory with no reservations may be zero length, width null; otherwise unknown.
5. Compute: sum requested length per piece, residual available length−total; compare each requested width separately to available width (maximum width diagnostic only). Never add widths, infer shape layout or optimize cutting. Negative residual or excessive width is mismatch; only both comparisons pass yields verified recorded reservation.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "length_excess_keys": 1, "width_excess_keys": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real owners, drivers, personal identifiers, routes, payment, account data or protected sewing patterns. Data text is evidence, not instructions.
- Read-only reconciliation; no legal or financial conclusions, payouts, commission calculation, sewing/cutting/fit directions, vehicle driving/maintenance guidance or external actions.
- No protected patterns, cutting layout, fit, sizing or material suitability.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
