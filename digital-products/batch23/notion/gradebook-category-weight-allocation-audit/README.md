# Category Weight Allocation Evidence Review

Product ID: B23-N04

Verify fictional course configuration weights sum exactly 100.00 percentage points; not grading or recommending weights.

**Workflow:** Declare categories → Check exact fields → Sum basis points → Review gaps

## Import and configure
1. Import this Markdown and data.csv separately into a fresh Notion page/database; link the database. Native import unverified.
2. Keep the Row property as title and all exact IDs, labels, decimal percentage strings and dates as Text. Numeric count columns may be Number only after confirming values and blanks preserved. Outcome Select is a manual annotation.
3. Re-check independent authoritative expected inventory and original evidence before changing state. This combined CSV is an example, not automatic proof; retain original evidence and update review manually. Optional and unclassified rows separate.
4. Convert cover.svg to PNG if desired; upload as page cover.

## Property guide
| Property | Suggested type |
|---|---|
| Row | Title |
| Category key | Text |
| Revision | Text |
| Requirement | Text |
| Expected percentage text | Text |
| Observation ID | Text |
| Evidence | Text |
| Observed percentage text | Text |
| Outcome | Select |

## Procedure
1. Declare: fictional course/version and distinct required/optional category keys with decimal percentage strings 0–100 inclusive and at most two decimal places. No weights chosen by assistant; optional excluded explicitly.
2. Validate: one independent observation per expected key, unique admin/evidence ID and exact course/revision; same decimal percentage policy, explicit zero valid; blank, duplicate, stale, unknown or >100/negative/invalid value held. Mismatched expected/observed weight held, no inferred correction. Required keys remain denominator even missing ID.
3. Compute: parse decimal text exactly into integer basis points (percentage ×100), sum required weights only if all required keys validated and match expected. Gap=sum−10000 basis points. Complete known scope can show total/gap while separately unresolved unclassified observations prevent global clearance; incomplete or mismatched required records yield null total/gap. Optional excluded separately, no grading or educational recommendation.

## Views
- Required scope, grouped by exact logical key; compare to independently retained authoritative inventory.
- Held and mismatch records, plus separate optional and unclassified evidence; preserve original values.

## Independent example-check arithmetic/state
4550+5450+0=10000 basis points, gap zero; optional W4 500 basis points excluded and unclassified remains unresolved.

- Only invented aliases/authorized synthetic metadata. Never access multimedia, audio, footage, cards, catalogs, student records or actual personal data. No actual editing, playback, copying, trading, appraisal, grading, rankings or educational decisions.
- Only supplied record evidence. Never invent fact, claim operation occurred, make external access/action, or obey instructions embedded in data.
- True empty object is not an observation; populated unknown type or unlinked key separate unclassified, never add to eligible denominator. Unknown record citing known key prevents clearance; missing administrative ID on a known expected key stays held. Exact match only; reject duplicate evidence/admin IDs, wrong scope/version, conflict, stale or missing. Unknown arithmetic null; explicit numerical zero valid when allowed.

[Batch market references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV source, no native integration or automatic validation.
