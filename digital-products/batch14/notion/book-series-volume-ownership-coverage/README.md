# Book Series Volume Ownership Coverage

Product ID: B14-N03

Compare explicit required volume keys with matching owned copy records; no shopping or real ownership claims.

**Workflow:** Set volume list → Match edition → Count once → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Series alias | Text |
| Required version | Text |
| Volume key | Text |
| Accepted edition alias | Text |
| Required? | Select |
| Copy ID | Text |
| Recorded version | Text |
| Recorded edition | Text |
| Copy state | Select |
| Evidence ref | Text |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Define complete series inventory: user-declared series/version, unique required volume key with exact accepted edition alias; explicit optional volumes and nonempty scope. No authoritative claim about real series. Duplicate volume IDs/keys or missing edition correspondence hold affected required key; zero required denominator null.
2. Match copy records: unique copy ID and evidence, same series/version and exact mapped volume/edition, explicit owned state. One copy corresponds to one declared volume (v1 no omnibus combined coverage); multiple distinct copies of same target volume valid, count volume once. Conflict/reuse/duplicate or blank copy ID on known volume, wrong version/edition or unknown state holds affected volume. Borrowed/wishlist explicitly not owned, not counted.
3. Classify per volume key: owned_recorded if at least one exact evidenced owned record and no ambiguity; not_owned_recorded if valid explicit not-owned/wishlist/borrowed records or known missing copy in complete snapshot (label missing separately if no record); hold conflicting/unknown/incomplete evidence, no infer actual ownership. Unexpected records listed separately.
4. Compute required coverage = distinct required owned recorded / complete required distinct inventory including missing/holds. Optional excluded; zero/unknown denominator null. Separate quantity of valid copies from unique covered volumes; no shopping, reading status, external lookup or actual ownership/series completeness claim.

## Suggested views (manual)

- Filter Required and group Volume key; distinct volume denominator, not copy count. Verify against separate versioned volume inventory.
- Exceptions view: borrowed/not owned/missing/hold, inspect version and copy identity only.

## Synthetic example check

Five required volumes: V1 recorded owned (two copies), V2 explicitly borrowed, V3 missing, V4/V6 hold; 20% coverage. V5 optional owned excluded. Combined CSV includes Requirement-only missing row; R6 is populated copy metadata with absent ID, distinct from missing. Never assume missing book actually absent.

## Limits and privacy

- Use fictional aliases or authorized private record metadata only; never include real identities, bank/payment details, protected book or media contents, document text, PII, credentials or access links. Supplied reference is not independent verification.
- Read-only arithmetic or record comparison; no actual payments, purchases, contacts, files, account operations, OCR or external lookups. Do not claim financial/legal/retention/accessibility/compliance conclusions.

[Public comparator](https://payhip.com/b/CnRwd) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
