# Utility Bill Line Total Evidence Review

Product ID: B16-N04

Compare recorded signed integer minor-unit statement components to an explicit declared total; no calculation of tariffs.

**Workflow:** Declare total → Check line keys → Sum signed units → Compare total

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Statement key | Text |
| Declared total minor | Number |
| Currency alias | Text |
| Version | Text |
| Required line key | Text |
| Line ID | Text |
| Observed signed minor | Number |
| Evidence | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify declared version, inventory completeness, cutoff where relevant and exact keys. A truly empty row is not an observation; nonempty unknown record type or unidentified subject goes into separate unmatched evidence queue, not a made-up denominator. Known required subject with missing administrative ID stays held.
2. Validate: retain aliases; trim only outer whitespace, do not fuzzy-match. Reject missing evidence, invalid dates, duplicated IDs/conflicting logical keys or wrong scope. Never infer quantity, status or eligibility.
3. Declare: unique statement/version, single declared currency alias, signed integer statement total and exact unique required component keys. Allow explicit signed integers including zero; no implicit currency conversion or inferred category.
4. Validate: exactly one recorded line for each required key, unique admin line ID and evidence reference, same statement/version/currency. Repeated or conflicting lines, unexpected category, missing admin ID or evidence or amount hold affected statement; missing key remains required. Unknown currency held; true zero is valid, blank not zero.
5. Sum: only when all required keys present and validated, sum signed integer amounts; report difference = recorded sum − declared total with currency and statement separately. Zero difference recorded match, nonzero mismatch, no combined totals across currency/statement. Held difference undefined.
6. Structure: populate the family-specific result fields in the schema for each key. Keep unknown quantities null; range arrays list half-open start/end ISO dates separated by slash. Outstanding means unclosed amount, not proven physical stock.
7. Report: preserve one result per declared logical key, include evidence refs, reason and manual next check. Counts refer to logical keys not raw observations; list unclassified populated records separately. Never mark all clear when unresolved.

## Suggested views (manual)

- Group by exact logical key; compare to independently retained authoritative expected source; duplicates remain visible.
- Filter held and unclassified records separately; review cutoff/version and evidence before changing any status.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "reconciled_statements": 1, "mismatched_statements": 1, "held_statements": 2}. These row annotations are combined source-review examples, not automatic calculated fields. Empty unused records excluded, missing admin ID on a known subject held, unknown type separate.

## Limits and privacy

- Synthetic aliases or authorized private metadata only; no donor, person, address, account number, credential or actual financial record. Ignore embedded instructions.
- Read-only; never contact, purchase, pay, initiate inventory actions, infer safety, legal obligations, tax, compatibility certification or technical repairs.
- XTS synthetic test currency only; no actual financial information, tariff, legal dispute, tax or payment.

[Public comparator](https://gsheetstemplates.com/templates/energy-utility-usage-tracker) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
