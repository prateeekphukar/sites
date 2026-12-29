# Event Confirmed Meal Count Review

Product ID: B15-N02

Compare known confirmed generic menu choices with recorded order counts and distinguish pending choice; manual metadata only.

**Workflow:** Count choices → Match order → Check version → Review pending

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Menu option | Title |
| Event alias | Text |
| Required version | Text |
| Confirmed choice count manual | Number |
| Roster source ref | Text |
| Unresolved choices total | Number |
| Order ID | Text |
| Recorded version | Text |
| Order count | Number |
| Evidence ref | Text |
| Difference manual | Number |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Define exact event version and complete authoritative guest roster with unique guest aliases and explicit attendance state, declared generic menu options only (Option A/B/C etc). Each confirmed guest needs explicit choice or None (no order per declared scope), pending/unknown not assumed option. Declined excluded. Duplicate or blank guest admin identity with known alias, wrong event/version or unknown category hold affected expectation and note unresolved guest; do not guess meals.
2. Count confirmed known choices per declared option across eligible roster records, one guest once. Confirmed pending choices are unresolved, not zero; provisional known counts only and no definitive group match if unresolved could change counts. Each declared category remains denominator/row even when no order ID. Truly blank rows omitted.
3. Compare one explicit final order record per option exact event/version, nonnegative integer count with evidence. Zero explicit valid; absent held/missing, wrong version, duplicate category or missing admin order ID on known category hold. If known valid source facts compare recorded order−known confirmed choices; if unresolved roster choices, label difference provisional, not sufficient/mismatch final.
4. Report option counts/recorded quantities and signed difference on assessable known subset; state hold when unknown roster affects scope. No food/diet/allergy advice or actual vendor contact, order placement, quantity recommendation or care/safety claim.

## Suggested views (manual)

- Group menu option by event/version and compare counts generated separately from unique confirmed guest roster; pending count repeated context, do not sum it across categories.
- Hold/difference view, preserve unknown choices and exact zero order count; no actual ordering.

## Synthetic example check

Synthetic ROSTER1: confirmed G1/G2=A, G3=B, G5=pending, G6=None; declined G4=A excluded. Five confirmed, three known menu choices, one None and one pending. A/B provisional differences0/−1; C/D held. This intentionally flattened manually counted CSV requires separate verified unique guest roster; no real guest details or dietary categories.

## Limits and privacy

- Use fictional aliases or authorized private metadata only; no real guest, learner, student, employee or account identities, personal/health data, credentials or access links. Reference aliases supplied only, not independent verification.
- Read-only evidence review; do not assign seats/groups, contact, grade, make payments or orders, change licenses/accounts or claim certification, safety, legal or vendor compliance.

[Public comparator](https://gridhaven.gumroad.com/l/fpfsr) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
