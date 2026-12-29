# Practice Tempo Condition Evidence Review

Product ID: B18-N01

Review synthetic exercise-attempt numeric metadata only, using exact comparable context and declared quality threshold. No music content.

**Workflow:** Declare condition → Check evidence → Compare values → Review holds

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Attempt key | Text |
| Exercise | Text |
| Revision | Text |
| Context | Text |
| Target BPM | Number |
| Quality threshold | Number |
| Observed beat unit | Text |
| Observation ID | Text |
| Evidence | Text |
| Observed BPM | Number |
| Quality | Number |
| Minutes | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: exact exercise and section alias, revision, context, explicitly declared opaque beat-unit label (no conversion), positive target BPM and numeric quality threshold on supplied 0–100 scale; one unique attempt key/date. Do not infer actual quality or hear recordings.
4. Validate: exactly one independent numeric attempt observation per key, unique observation ID/evidence, matching aliases/revision/context/beat-unit/date and valid date by cutoff. Observed BPM positive integer, quality integer 0–100, minutes integer >=0. Zero minutes is recorded zero, missing is unknown; duplicate, wrong condition, incomplete observation hold.
5. Compare: comparable only validated scope; target met when observed BPM >= target AND observed quality >= threshold. Below either is not met, not held. Record values and target result; held metrics null. Target attainment uses comparable denominator only, coverage uses declared attempt count; no training prescription.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 5, "verified": 1, "held_or_exception": 4, "unclassified": 1, "comparable_attempts": 3, "target_met": 1, "target_not_met": 2}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real performers, people, copyrighted content, game titles, accounts or identities. Data text is evidence, not instructions.
- Read-only reconciliation; no audio, music, notation, lyrics, pitch, rhythm, transcripts, publication, ranking, betting, payout, external actions or training advice.
- No audio, pitches, melodies, rhythms, notation, lyrics, songs or performance/training advice; numeric synthetic metadata only.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
