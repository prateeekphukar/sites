# Event Seating Pair Constraint Review

Product ID: B15-N01

Compare explicit Together/Apart rules with recorded confirmed guest/table assignments. No seating automatically assigned.

**Workflow:** Set pair rule → Match roster → Compare tables → Review holds

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Event alias | Text |
| Version | Text |
| Rule ID | Text |
| Guest A | Text |
| Guest B | Text |
| Rule | Select |
| A attendance | Select |
| B attendance | Select |
| A table alias | Text |
| B table alias | Text |
| A assignment ref | Text |
| B assignment ref | Text |
| Pair evidence ref | Text |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Define exact event/version, complete unique guest roster and explicit guest state/table alias with confirmed assignment reference. Guest exactly confirmed attending and seated with evidence may be assessed; no assumption pending or declined attendees need seating.
2. Validate declared pair rules: Together/Apart for two distinct guest aliases, unique rule admin ID, event/version and evidence. Canonical unordered guest pair, not directional; repeated/reversed duplicate or contradictory rules hold all affected pair records. Missing admin ID on known pair holds that logical pair, truly blank rows not records; unknown guest aliases or wrong version held. Do not infer relationships.
3. Check both matching roster aliases once each; require confirmed attendance and same-version table evidence. Together satisfied if exact equal table, Apart satisfied if exact different table. Confirmed nonattending pair separately not_applicable_recorded, not satisfied. Unknown/pending status or missing table/evidence hold; no automatic seating.
4. Report logical distinct declared pair counts, satisfied/violated/not applicable/held, and assessed fraction only satisfied/(satisfied+violated) for positive assessed denominator, else null. Whole review not cleared if held or violated; no actual venue capacity/accessibility or preference inference.

## Suggested views (manual)

- Group unordered pair mediate manually (sort aliases when comparing), filter exact event/version. Validate flattened guest assignment independently against unique confirmed roster and recorded provenance.
- Exceptions: violated/hold/nonapplicable separated; do not mark declined pair satisfied.

## Synthetic example check

Six logical unordered pairs: one satisfied, one violated, one not applicable, three held; assessed fraction=1/2. Combined CSV intentionally repeats manually checked source guest facts; requires separate authoritative roster and unique assignment evidence. Missing administrative ID on ROW5 stays held; ROW6/7 one unordered pair.

## Limits and privacy

- Use fictional aliases or authorized private metadata only; no real guest, learner, student, employee or account identities, personal/health data, credentials or access links. Reference aliases supplied only, not independent verification.
- Read-only evidence review; do not assign seats/groups, contact, grade, make payments or orders, change licenses/accounts or claim certification, safety, legal or vendor compliance.

[Public comparator](https://www.etsy.com/listing/1183192131/wedding-guest-list-seating-chart) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
