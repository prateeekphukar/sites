# Scan Page Order Completeness Reconciliation

Product ID: B14-N04

Check expected original page ordinals against manually recorded exported positions; no actual scan files.

**Workflow:** Set ordinals → Match positions → Check sequence → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Document alias | Text |
| Expected version | Text |
| Expected pages | Number |
| Source ordinal | Number |
| Record ID | Text |
| Observed version | Text |
| Exported position | Number |
| Evidence ref | Text |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Validate document inventory: exact fictional doc alias/version, explicit required page ordinals 1..N with known positive integer N and evidence; unique document ID/version and complete expected interval. Zero expected held/undefined, absent or duplicate document identity held. Do not access files or infer page count from filename.
2. Validate observations: unique scan record ID, exact document alias/version, positive integer original page ordinal and exported position, supplied manual evidence and recognized expected range. Missing administrative ID on populated known document/ordinal row holds that logical page; truly empty row not a record. Duplicate source ordinal or exported position, extra/out-of-range ordinals/positions, missing/unknown evidence or wrong version held. Explicit excluded page held for review, not automatic acceptance.
3. Compare sets and order: each ordinal 1..N must have exactly one valid recorded match with exported position equal to ordinal. Missing source ordinal = missing (if snapshot complete); mismatched position = out_of_order; conflicting/invalid matches hold. Count distinct expected logical ordinals and actual observation rows separately. An extra row or duplicate position prevents document-level clear even if total rows=N.
4. Report counts/matched coverage on complete positive expected denominator incl holds, missing and order mismatches. Clear_recorded only if all required ordered matches, no extra/conflict and complete scope; otherwise hold; not actual file completeness, OCR accuracy, legal admissibility or destruction authorization.

## Suggested views (manual)

- Group source ordinal for same document/version and compare expected set 1..N; use target position sort to inspect ordering. Count distinct expected ordinals, not raw rows.
- Hold/out-of-order/missing/extra view: investigate duplicate IDs and blank administrative ID on populated known page.

## Synthetic example check

N=6; 7 received record rows (excluding expected-only REQ6). Page1 matched; pages2/3 out of order; pages4/5 held; page6 missing; ROW7 extra/wrong version. 1/6 ordered matches. Combined manual CSV distinguishes expected-only row and actual record lacking admin ID; verify expected register separately, zero N does not pass.

## Limits and privacy

- Use fictional aliases or authorized private record metadata only; never include real identities, bank/payment details, protected book or media contents, document text, PII, credentials or access links. Supplied reference is not independent verification.
- Read-only arithmetic or record comparison; no actual payments, purchases, contacts, files, account operations, OCR or external lookups. Do not claim financial/legal/retention/accessibility/compliance conclusions.

[Public comparator](https://recordsmanagement.uoregon.edu/scanning) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
