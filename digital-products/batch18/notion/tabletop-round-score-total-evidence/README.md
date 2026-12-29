# Tabletop Round Score Total Evidence Review

Product ID: B18-N04

Compare supplied synthetic voluntary non-gambling round points to explicitly reported total only.

**Workflow:** Declare rounds → Check evidence → Sum points → Compare totals

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Subject key | Text |
| Participant alias | Text |
| Revision | Text |
| Reported total | Number |
| Required round | Text |
| Observation ID | Text |
| Evidence | Text |
| Observed points | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: unique synthetic session/game/revision/participant alias and explicit required round labels unique and complete, declared signed integer total points. No game rules or win conditions. Zero is valid integer.
4. Validate: exactly one independently recorded line per required round, unique admin ID/evidence, exact session/game/revision/participant, signed integer points including zero. Unknown/extra round key, duplicate/conflict, missing or wrong version hold whole subject; missing admin ID on known round stays in denominator. No inferred values.
5. Compute: only complete exact round inventory, sum signed integers and difference = observed sum − reported total; verify exact zero difference otherwise mismatch. Report required count and held/null sums for unresolved subjects, never compare participants for ranking or winner, no financial analogy.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "complete_subjects": 2, "exact_matches": 1, "mismatches": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real performers, people, copyrighted content, game titles, accounts or identities. Data text is evidence, not instructions.
- Read-only reconciliation; no audio, music, notation, lyrics, pitch, rhythm, transcripts, publication, ranking, betting, payout, external actions or training advice.
- Non-gambling game/participant aliases; unitless points, no betting, stakes, payouts, rules, winning, rankings, actual names or game content.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
