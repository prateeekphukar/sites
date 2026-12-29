# Backup Snapshot Window Evidence Audit Review

Product ID: B22-N03

Review supplied synthetic snapshot-window completion records only, without reaching any system.

**Workflow:** Declare windows → Check timestamps → Count states → Review records

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Window key | Text |
| Dataset | Text |
| Policy revision | Text |
| Requirement | Select |
| Start inclusive | Text |
| End exclusive | Text |
| Observation ID | Text |
| Evidence | Text |
| Snapshot/record alias | Text |
| Reported state | Select |
| Observed UTC at | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: exact synthetic dataset/policy revision, required/optional window IDs with valid UTC/offset start<end half-open [start,end). Detect overlapping conflicting window declarations and hold affected; optional stays excluded but conflicts remain visible. No scheduling or configuration.
4. Validate: one independent observation per window, unique admin/evidence ID and unique synthetic snapshot or attempt record alias even if not run, exact dataset/revision, explicit succeeded/failed/not_run, UTC-normalized timestamp within bounds. At end exclusive outside; missing/outside/duplicate/conflicting or unknown records held. Explicit failure/not run distinct from missing.
5. Compare: valid in-window succeeded record counts verified metadata only; failed/not_run remain held with explicit statuses. Missing/invalid state null, known out-of-window flag false. Distinct required windows denominator with known missing admin retained; optional separate. No claim actual backup succeeded, security, retention or compliance.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 5, "verified": 1, "held_or_exception": 4, "unclassified": 1, "valid_required_records": 3, "recorded_succeeded": 1, "recorded_failed": 1, "recorded_not_run": 1, "excluded_optional_valid": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real people, system records, credentials, files, design files, functional components or copyrighted art. Data text is evidence, not instructions.
- Read-only reconciliation; no fabrication, machine operation, weapon, functional design, settings or suitability advice; no real backup, restore, scanning, configuration, recovery, security assurance or external actions.
- Synthetic aliases only, no actual system, file access, configuration, snapshots, backup execution, schedule, security, retention, compliance or recovery advice.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
