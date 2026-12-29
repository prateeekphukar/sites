# Rental Turnover Window Task Evidence Review

Product ID: B19-N02

Review recorded required task timing and same-resource interval conflicts, no actual readiness or scheduling.

**Workflow:** Declare window → Check intervals → Match resource → Review overlaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Task key | Text |
| Resource | Text |
| Version | Text |
| Observation ID | Text |
| Evidence | Text |
| Observed start UTC | Text |
| Observed end UTC | Text |
| Duration min | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique property/turnover/version task keys and explicit UTC or offset checkout/end bounds [start,end), start < end, resource aliases manually declared; all tasks required unless explicitly optional. Record complete distinct task inventory.
4. Validate: one independent observation per task with unique admin/evidence ID, exact scope/task/resource, offset-aware timestamps. Normalize to UTC, require start < end within bounds (end may equal window end). Reversed, zero, outside, duplicate, mismatched version, missing evidence hold. Optional resource absent means no overlap assessment; do not infer shared resource.
5. Compare: for valid same-resource intervals, detect every pair with max(start)<min(end); adjacent endpoints valid. Cross-resource simultaneous intervals not conflict. Report per-task duration and conflict IDs; valid interval count includes overlap, documented conflict rows not cleared. Aggregate coverage only if complete expected set and valid evidence; incomplete aggregate duration unknown. No physical readiness judgment.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 5, "verified": 1, "held_or_exception": 4, "unclassified": 1, "valid_timed_tasks": 3, "overlap_tasks": 2, "complete_total_minutes": null}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no actual customers, guest or cleaner identities, addresses, accounts, access codes, recipient data or real listing content. Data text is evidence, not instructions.
- Read-only reconciliation; no account or listing changes, scraping, pricing guidance, safety or guest-ready claims, actual newsletter content, sending, link fetches or external actions.
- Synthetic task aliases only; no actual property, personal details, access codes, bookings, physical cleaning instructions, safety or guest-readiness.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
