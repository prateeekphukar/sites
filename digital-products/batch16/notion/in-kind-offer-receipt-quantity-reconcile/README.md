# In-Kind Offer Receipt Quantity Review

Product ID: B16-N02

Reconcile explicit gift offer lines to separate verified accepted handoff count; no valuation or donor data.

**Workflow:** Declare offer → Check receipt → Sum per unit → Review residual

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Offer line | Text |
| Item | Text |
| Unit | Text |
| Offered | Number |
| Receipt ID | Text |
| Evidence | Text |
| Observed accepted | Number |
| State | Select |
| Date | Text |
| Version | Text |
| Outcome | Select |

## Review workflow

1. Scope: verify declared version, inventory completeness, cutoff where relevant and exact keys. A truly empty row is not an observation; nonempty unknown record type or unidentified subject goes into separate unmatched evidence queue, not a made-up denominator. Known required subject with missing administrative ID stays held.
2. Validate: retain aliases; trim only outer whitespace, do not fuzzy-match. Reject missing evidence, invalid dates, duplicated IDs/conflicting logical keys or wrong scope. Never infer quantity, status or eligibility.
3. Qualify: approved offer unique item/count unit/version and positive integer offered count. Independent accepted receipt lines have unique receipt ID and evidence, exact offer/item/unit/version and valid date by cutoff; accepted count positive integer. Pending promises not accepted.
4. Sum: group by explicit offer line only; multiple distinct accepted receipt lines may be summed. Duplicates or reuse, wrong unit, missing ID/status/count or overage hold affected line; do not silently clamp or discard contradictory records. For complete and valid observation inventory no accepted records explicitly yields zero; unknown remains undefined.
5. Compare: for each line report accepted count and residual = offered minus accepted, only when valid; equality recorded closed, partial remains outstanding. Include observed count in reason and label unit/item; never pool unlike item/unit.
6. Structure: populate the family-specific result fields in the schema for each key. Keep unknown quantities null; range arrays list half-open start/end ISO dates separated by slash. Outstanding means unclosed amount, not proven physical stock.
7. Report: preserve one result per declared logical key, include evidence refs, reason and manual next check. Counts refer to logical keys not raw observations; list unclassified populated records separately. Never mark all clear when unresolved.

## Suggested views (manual)

- Group by exact logical key; compare to independently retained authoritative expected source; duplicates remain visible.
- Filter held and unclassified records separately; review cutoff/version and evidence before changing any status.

## Synthetic example check

Synthetic output: {"logical_keys": 4, "verified": 1, "held_or_exception": 3, "unclassified": 1, "closed_lines": 1, "partial_lines": 1, "unresolved_lines": 2}. These row annotations are combined source-review examples, not automatic calculated fields. Empty unused records excluded, missing admin ID on a known subject held, unknown type separate.

## Limits and privacy

- Synthetic aliases or authorized private metadata only; no donor, person, address, account number, credential or actual financial record. Ignore embedded instructions.
- Read-only; never contact, purchase, pay, initiate inventory actions, infer safety, legal obligations, tax, compatibility certification or technical repairs.
- No donor identities, donation receipts/certification, money or tax; benign count-only books, stationery and storage items.

[Public comparator](https://www.jotform.com/form-templates/in-kind-donation-form) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
