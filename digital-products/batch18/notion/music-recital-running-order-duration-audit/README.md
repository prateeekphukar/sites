# Running Order Duration Evidence Review

Product ID: B18-N02

Audit original generic synthetic performance slot aliases, order and numeric duration seconds only.

**Workflow:** Declare order → Check slots → Sum seconds → Review totals

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Slot key | Text |
| Version | Text |
| Expected position | Number |
| Expected duration s | Number |
| Expected transition s | Number |
| Observation ID | Text |
| Evidence | Text |
| Observed position | Number |
| Observed duration s | Number |
| Observed transition s | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique expected slot keys in exact revision, positions consecutive 1..N, nonnegative integer planned duration and outgoing transition seconds including explicit 0 (including final transition if provided). Optional declared event window nonnegative seconds, no inferred schedule.
4. Validate: exactly one observed row per required slot with unique ID/evidence, matching event/version, explicit observed position/duration/transition; nonnegative integer seconds. Duplicate position, slot or contradictions held. Missing expected slot remains denominator; unknown/extra observed slot unclassified. Do not estimate missing duration.
5. Compare: report planned slot total duration+transition, valid observed total, signed difference observed−planned; position mismatch or any explicit component mismatch is not met even if totals equal. For whole event report comparable complete totals only when every slot and position is valid and source complete; if not, observed and difference null, planned total still known if expected inventory valid. Window comparison is arithmetic only, never scheduling/publishing.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "planned_total": 415, "observed_total": null, "total_difference": null, "valid_observed_slots": 2}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real performers, people, copyrighted content, game titles, accounts or identities. Data text is evidence, not instructions.
- Read-only reconciliation; no audio, music, notation, lyrics, pitch, rhythm, transcripts, publication, ranking, betting, payout, external actions or training advice.
- No song names, audio, notation or actual event scheduling; synthetic numeric metadata only.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
