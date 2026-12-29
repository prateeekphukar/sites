# Vehicle Odometer Trip Coverage Review

Product ID: B17-N03

Audit interval coverage of synthetic odometer bounds and explicit trip evidence, no route or vehicle advice.

**Workflow:** Declare bounds → Validate trips → Union intervals → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Interval key | Text |
| Version | Text |
| Unit | Text |
| Opening | Number |
| Closing | Number |
| Trip ID | Text |
| Evidence | Text |
| Start | Number |
| End | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: exact vehicle alias/version/interval and same declared distance unit, nonnegative integer opening and closing, closing >= opening. Half-open [opening,closing), zero window separately no positive coverage denominator; held if contradicted by trips.
4. Validate: each trip unique ID/evidence, exact vehicle/version/unit, endpoints nonnegative integers within bounds, end >= start. Zero-length explicit trip recorded separately, contributes zero; reversed/outside/duplicate or missing evidence hold scope. Adjacent endpoints valid.
5. Calculate: union of half-open trip intervals; gap = closing−opening minus union length, overlap measure = length covered at least twice, not pairwise sum. Report gap/overlap spans in reason and both measures; if both, preserve both rather than clear. Held metrics null. No extrapolation to travel, routes or behavior.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "gap_distance_valid": 2, "overlap_distance_valid": 2}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real owners, drivers, personal identifiers, routes, payment, account data or protected sewing patterns. Data text is evidence, not instructions.
- Read-only reconciliation; no legal or financial conclusions, payouts, commission calculation, sewing/cutting/fit directions, vehicle driving/maintenance guidance or external actions.
- No real vehicle identifiers/routes, driving, maintenance or mileage reimbursement.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
