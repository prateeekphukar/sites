# Language Scenario Intent Evidence

Product ID: B12-N03

Review role-play intent evidence supplied by a coach or learner, without assessing language proficiency.

**Workflow:** Set intent list → Match attempt → Check evidence → Review coverage

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Scenario ID | Text |
| Scenario version | Text |
| Attempt ID | Text |
| Intent ID | Text |
| Intent alias | Text |
| Required? | Select |
| Recorded version | Text |
| Observation UTC | Text |
| Evaluator outcome | Select |
| Evidence alias | Text |
| Review outcome | Select |
| Review note | Text |

## Review workflow

1. Define one role-play scenario version and exact attempt ID, complete inventory of unique required intent IDs with owner/coach-defined plain-language meanings, cutoff and allowed observation timestamps. No learner name, recording or actual transcript. Required intents distinct; zero required does not imply complete. Optional IDs tracked separately.
2. Validate observations: exact scenario ID/revision, attempt, intent ID, unique observation/ref, timestamp within attempt and ≤ cutoff; supplied evaluator outcome verified/attempted/not_yet/unknown. Do not interpret language correctness yourself. Duplicate/conflicting observations or undocumented evidence, wrong version/attempt, ambiguous intent ID/time hold the affected row; unexpected evidence refs separate.
3. Classify intent: one documented explicit verified observation → verified_recorded; explicit attempted or not_yet → attempted_recorded or not_yet_recorded, unknown/missing evidence hold; missing required row hold, not a learning failure. Only complete verified record coverage counts. Optional observations separately reported and do not increase required denominator.
4. Calculate verified coverage: verified required distinct intents / all required distinct intent IDs if complete inventory and positive denominator, holds included denominator. If zero/unknown denominator, null; no proficiency/CEFR/fluency or grading claim, no fabricated transcript or response. Report manual clarification and practice evidence gaps only.

## Suggested views (manual)

- Filter same scenario version/attempt and required intent; group Intent ID and count distinct required IDs.
- Optional, missing or held view; preserve evaluator records, not transcript.

## Synthetic example check

AT1 window 10 Jun 10:00–10:10Z, cutoff 10:15Z. 5 distinct required intents, one verified and one attempted, three held; 20% recorded required coverage; I5 optional verified excluded. This combined manually annotated CSV requires a separate authoritative intent list for scope verification; add a Requirement-only row for missing observation. No actual coach/learner judgement or transcript.

## Limits and privacy

- Use fictional aliases or privately authorized records. No real customer, learner, identity, transcript, credentials, or body measurements. Input references are supplied facts, not independently verified evidence.
- Read-only calculation or record review, no actual external action. Do not reproduce protected recipe text, knitting patterns, illustrations, or transcripts. Do not claim performance, quality, safety, health or financial outcomes.
- Use only supplied evaluator status, even when a sample seems linguistically correct; do not make linguistic judgments beyond supplied facts, grade a real learner, infer CEFR/fluency or claim proficiency.
- No real utterances, recordings, names, learner demographics, contact or external evaluation; original scenario intent labels only.

[Public comparator](https://www.notion.com/templates/language-mastery) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
