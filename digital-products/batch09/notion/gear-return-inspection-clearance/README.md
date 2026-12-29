# Gear Return Inspection Clearance

Product ID: B09-N04

Reconcile each loan’s expected components against actual return evidence and explicit inspection outcome. Partial, damaged, duplicate, unknown or pending records stay unavailable for manual review.

**Workflow:** Check issue → Match returns → Verify inspection → Hold exceptions

## Import and configure

1. Import this Markdown page, then separately import `data.csv` as a database. Link the database to this page. Use a fresh snapshot per move, home or set of loans rather than mixing periods.
2. Set the property types below; keep IDs and evidence aliases as Text. Exact ISO timestamps remain Text unless configured and tested. Keep original CSV as an untouched reference, and review import values before replacing the fictional rows.
3. Add the suggested manual views; status and review notes are human-reviewed annotations, not automation or calculated formulas. Use original records to re-evaluate every outcome after editing.
4. Optionally export `cover.svg` to PNG and use as cover. No external image assets.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Loan ID | Text |
| Component ID | Text |
| Expected qty | Number |
| Issue timestamp UTC | Text |
| Returned qty | Number |
| Return timestamp UTC | Text |
| Issue evidence ref | Text |
| Return evidence ref | Text |
| Inspection status | Select |
| Inspection timestamp UTC | Text |
| Inspection evidence ref | Text |
| Component outcome | Select |
| Review note | Text |

## Workflow

1. Use one authoritative issue manifest and one current return record per loan/component. Require exact loan ID, component alias, positive whole expected issued count and issue evidence. A ready status is a supplied inspection record, not this kit making a technical safety judgment.
2. Hold both conflicting/duplicate composite keys or repeated row/evidence aliases, unexpected components, inconsistent issue counts, negative/noninteger counts, unknown outcomes and any incomplete/uncertain return. For a complete manifest, expected but unreturned component gets a held row; if manifest completeness unknown the whole loan stays held.
3. Component clear candidate only if returned count exactly equals expected count and exact post-return explicit Ready inspection has nonempty evidence for the same loan and component. Damaged, Pending, Unknown or stale inspection must be held; do not infer readiness from quantity alone. Require timezone-explicit timestamps and issue ≤ return < inspection ≤ review as-of; hold invalid, stale or missing chronology. For the fictional rows, use as-of 2027-01-12T17:00:00Z. Verify evidence and chronological order in original authorized records.
4. Entire loan clear candidate only when every distinct expected component is a clear candidate and no unexpected or held component remains. Report partial outcomes without declaring a loan ready merely because one component is complete. Human approval and applicable separate inspections remain necessary. Never mark equipment available or certify safety.

## Suggested views (manual)

- Component holds — filter Component outcome Hold; group Loan ID and inspect every expected component.
- Loan review — group Loan ID; mark manually as a clear candidate only if all expected components clear and no exception.

## Example quality check

LOAN1 all components clear candidates; LOAN2 held due missing CASE despite LENS clear; LOAN3 damaged; LOAN4 pending; LOAN5 repeated TRIPOD. 1 loan clear candidate and 4 held. If inspection V2 missing, LOAN1 held.

## Data and scope boundaries

Anonymous gear/loan/evidence aliases only. No real borrower contact, real serials or photo links; no rental, charge, booking, service/repair/safety certification, marking gear available or modifying records.

## Market context (reference only)

- [Public comparable reviewed in parent demand scan](https://www.etsy.com/listing/4512507473/tool-checkout-tracker-excel-template): topic evidence only, not a source of copied artwork, layout or content. Original review workflow; no claim of verified sales.

Portable Markdown + CSV + original SVG; native Notion import, actual data and automation not verified.
