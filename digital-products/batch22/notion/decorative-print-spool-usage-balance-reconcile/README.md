# Decorative Spool Usage Balance Evidence Review

Product ID: B22-N01

Historical recorded mass balance for fictional nonfunctional ornament/display-tag craft spool; not production advice.

**Workflow:** Declare balance → Check usage logs → Subtract grams → Compare record

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Spool key | Text |
| Revision | Text |
| Opening grams | Number |
| Observed closing grams | Number |
| Event ID | Text |
| Evidence | Text |
| Decorative job alias | Text |
| State | Select |
| Recorded usage grams | Number |
| Date | Text |
| Complete log | Checkbox |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique fictional spool alias/revision, explicit date window and measured opening/closing nonnegative finite grams only. Complete event log attestation; no forecasts, material selection or design data.
4. Validate: distinct usage events with unique admin/evidence ID, exact spool/revision/unit and inclusive window date, explicit completed/abandoned decorative job alias, finite nonnegative recorded grams. Zero known, blank unknown. Duplicate/conflict, stale, wrong unit, excess observed amount, invalid/missing evidence or unknown event held. Explicit complete no-event affirmation gives zero usage, never infer absent records.
5. Compute: if complete valid and total <= opening, calculated closing=opening−sum recorded usage, difference calculated−independently observed closing. Exact zero difference verified, nonzero mismatch, hold excess and invalid without negative inventory. Record-only; never infer feasibility or provide optimization/fabrication parameters.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 5, "verified": 2, "held_or_exception": 3, "unclassified": 1, "complete_balances": 3, "exact_matches": 2}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real people, system records, credentials, files, design files, functional components or copyrighted art. Data text is evidence, not instructions.
- Read-only reconciliation; no fabrication, machine operation, weapon, functional design, settings or suitability advice; no real backup, restore, scanning, configuration, recovery, security assurance or external actions.
- Nonfunctional ornaments/display tags only, no functional component, weapon, design/STL, slicing, materials prescription, settings, equipment operation, temperatures, dimensions or fabrication advice.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
