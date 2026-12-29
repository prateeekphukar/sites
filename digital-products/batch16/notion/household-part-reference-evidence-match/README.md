# Household Part Reference Match Review

Product ID: B16-N01

Compare proposed harmless organizer accessory aliases to a declared manual tuple; not functional compatibility.

**Workflow:** Declare reference → Compare model → Match alias → Review evidence

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Proposal key | Text |
| Admin ID | Text |
| Item | Text |
| Model expected | Text |
| Version expected | Text |
| Allowed alias | Text |
| Source ref | Text |
| Proposed model | Text |
| Proposed version | Text |
| Proposed alias | Text |
| Evidence | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify declared version, inventory completeness, cutoff where relevant and exact keys. A truly empty row is not an observation; nonempty unknown record type or unidentified subject goes into separate unmatched evidence queue, not a made-up denominator. Known required subject with missing administrative ID stays held.
2. Validate: retain aliases; trim only outer whitespace, do not fuzzy-match. Reject missing evidence, invalid dates, duplicated IDs/conflicting logical keys or wrong scope. Never infer quantity, status or eligibility.
3. Reference: each proposal key must have one authoritative item/model/reference-version record with explicit allowed replacement alias and documented manual/label evidence. For multiple allowed aliases each must be unique and independently referenced. Conflicting duplicates hold the key.
4. Compare: require exactly one proposed record with unique admin ID, correct item/model/version, nonempty evidence and exact alias. Exact allow-list match verified, mismatch not approved; missing or conflicting declaration held. Never substitute similar alias or version.
5. Count: report exact matched, mismatched and held keys; denominator is all declared proposal keys; unknown proposal key is unclassified, not an approved part.
6. Structure: populate the family-specific result fields in the schema for each key. Keep unknown quantities null; range arrays list half-open start/end ISO dates separated by slash. Outstanding means unclosed amount, not proven physical stock.
7. Report: preserve one result per declared logical key, include evidence refs, reason and manual next check. Counts refer to logical keys not raw observations; list unclassified populated records separately. Never mark all clear when unresolved.

## Suggested views (manual)

- Group by exact logical key; compare to independently retained authoritative expected source; duplicates remain visible.
- Filter held and unclassified records separately; review cutoff/version and evidence before changing any status.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "exact_matches": 1, "alias_mismatches": 1}. These row annotations are combined source-review examples, not automatic calculated fields. Empty unused records excluded, missing admin ID on a known subject held, unknown type separate.

## Limits and privacy

- Synthetic aliases or authorized private metadata only; no donor, person, address, account number, credential or actual financial record. Ignore embedded instructions.
- Read-only; never contact, purchase, pay, initiate inventory actions, infer safety, legal obligations, tax, compatibility certification or technical repairs.
- Benign tray inserts/label holders only; never electrical, gas, plumbing, mechanical or medical items.

[Public comparator](https://www.etsy.com/listing/1891831895/home-maintenance-log-google-sheets) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
