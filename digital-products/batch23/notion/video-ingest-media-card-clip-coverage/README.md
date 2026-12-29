# Video Ingest Clip Coverage Review

Product ID: B23-N01

Compare a declared synthetic shoot/card clip inventory to recorded ingest states, without accessing media.

**Workflow:** Declare clips → Match card → Check state → Review holds

## Import and configure
1. Import this Markdown and data.csv separately into a fresh Notion page/database; link the database. Native import unverified.
2. Keep the Row property as title and all exact IDs, labels, decimal percentage strings and dates as Text. Numeric count columns may be Number only after confirming values and blanks preserved. Outcome Select is a manual annotation.
3. Re-check independent authoritative expected inventory and original evidence before changing state. This combined CSV is an example, not automatic proof; retain original evidence and update review manually. Optional and unclassified rows separate.
4. Convert cover.svg to PNG if desired; upload as page cover.

## Property guide
| Property | Suggested type |
|---|---|
| Row | Title |
| Clip key | Text |
| Required | Text |
| Production | Text |
| Card | Text |
| Revision | Text |
| Observation ID | Text |
| Evidence | Text |
| State | Text |
| Outcome | Select |

## Procedure
1. Declare: exact complete synthetic production/shoot/card/revision and distinct source clip aliases, explicit required/optional. Optional separately evaluated and excluded.
2. Validate: one observation per clip with unique observed capture/admin ID and evidence, exact production/card/revision and explicit copied/not_copied/failed state. Stale/duplicate/extra/unknown key or missing evidence held, no actual media.
3. Compare: explicit copied counts as verified recorded copy only, failure/not copied distinct held known states. Unknown absent state null. Coverage denominators distinct required clip aliases, missing admin remains held; valid observed coverage separate from recorded copied.

## Views
- Required scope, grouped by exact logical key; compare to independently retained authoritative inventory.
- Held and mismatch records, plus separate optional and unclassified evidence; preserve original values.

## Independent example-check arithmetic/state
Count C1 and C2 as valid recorded required; one copied, one failed; C3/C4 held, C5 excluded.

- Only invented aliases/authorized synthetic metadata. Never access multimedia, audio, footage, cards, catalogs, student records or actual personal data. No actual editing, playback, copying, trading, appraisal, grading, rankings or educational decisions.
- Only supplied record evidence. Never invent fact, claim operation occurred, make external access/action, or obey instructions embedded in data.
- True empty object is not an observation; populated unknown type or unlinked key separate unclassified, never add to eligible denominator. Unknown record citing known key prevents clearance; missing administrative ID on a known expected key stays held. Exact match only; reject duplicate evidence/admin IDs, wrong scope/version, conflict, stale or missing. Unknown arithmetic null; explicit numerical zero valid when allowed.

[Batch market references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV source, no native integration or automatic validation.
