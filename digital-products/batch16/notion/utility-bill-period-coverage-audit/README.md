# Utility Bill Period Coverage Review

Product ID: B16-N03

Audit half-open date intervals of supplied bill metadata; no metering or tariff inference.

**Workflow:** Declare interval → Check dates → Union days → Find gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Cycle key | Text |
| Bill ID | Text |
| Evidence | Text |
| Expected start | Text |
| Expected end exclusive | Text |
| Observed start | Text |
| Observed end exclusive | Text |
| Version | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify declared version, inventory completeness, cutoff where relevant and exact keys. A truly empty row is not an observation; nonempty unknown record type or unidentified subject goes into separate unmatched evidence queue, not a made-up denominator. Known required subject with missing administrative ID stays held.
2. Validate: retain aliases; trim only outer whitespace, do not fuzzy-match. Reject missing evidence, invalid dates, duplicated IDs/conflicting logical keys or wrong scope. Never infer quantity, status or eligibility.
3. Declare: exact synthetic service key, cycle/version, boundary semantics [start,end), unit day and expected interval with valid ISO calendar dates and start < end. Independent bill records unique ID and evidence and exact scope.
4. Inspect: validate every period and bounds; wrong version, reversed/zero period, out-of-bounds, repeated bill ID/evidence or unidentified service held; do not silently clip. Duplicate interval with distinct bill IDs counts overlap, not two unique covered days.
5. Calculate: for valid key, union all integer calendar days in expected interval. Gap days = expected days minus union; overlap days = number of distinct days covered by at least two records (not duplicated pair sum), adjacency valid. Report actual date ranges and counts, simultaneous gap and overlap noted; any invalid record makes definitive coverage held.
6. Structure: populate the family-specific result fields in the schema for each key. Keep unknown quantities null; range arrays list half-open start/end ISO dates separated by slash. Outstanding means unclosed amount, not proven physical stock.
7. Report: preserve one result per declared logical key, include evidence refs, reason and manual next check. Counts refer to logical keys not raw observations; list unclassified populated records separately. Never mark all clear when unresolved.

## Suggested views (manual)

- Group by exact logical key; compare to independently retained authoritative expected source; duplicates remain visible.
- Filter held and unclassified records separately; review cutoff/version and evidence before changing any status.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "gap_days_valid": 1, "overlap_days_valid": 2, "valid_period_keys": 3}. These row annotations are combined source-review examples, not automatic calculated fields. Empty unused records excluded, missing admin ID on a known subject held, unknown type separate.

## Limits and privacy

- Synthetic aliases or authorized private metadata only; no donor, person, address, account number, credential or actual financial record. Ignore embedded instructions.
- Read-only; never contact, purchase, pay, initiate inventory actions, infer safety, legal obligations, tax, compatibility certification or technical repairs.
- Do not infer consumption, actual meter readings, tariff, disputes or payments.

[Public comparator](https://beatthebill.com/tools/spreadsheets/utility-usage-log/) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
