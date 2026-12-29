# Book Edition Copy Identity Reconciliation

Product ID: B14-N02

Maintain distinct recorded editions and physical copy aliases without lookup, content or valuation.

**Workflow:** Set edition facts → Match copy IDs → Check conflict → Review ownership

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Edition alias | Text |
| Work alias | Text |
| Binding | Text |
| Language alias | Text |
| Format | Text |
| Supplied ISBN | Text |
| Copy ID | Text |
| Copy state | Select |
| Evidence ref | Text |
| Edition outcome | Select |
| Review note | Text |

## Review workflow

1. Validate edition register: supplied work alias, edition alias, binding/format and language, optional ISBN metadata. Normalize ISBN only by removing ASCII hyphens/spaces; validate solely shape (10 digits or final X, or 13 digits) if used, not checksum registration or external identity. Missing ISBN allowed. Duplicate edition aliases or same normalized identifier with conflicting metadata hold impacted editions; no dedup by same work/title alone.
2. Validate physical copy records: distinct copy ID, exact edition alias and matching metadata refs where supplied, explicit owned/loaned/borrowed/wishlist/unknown state and evidence. One copy ID record per physical instance; same ID duplicated/conflicted held (including missing admin copy ID with known edition), not merged. Distinct copy IDs for same edition legitimately multiple owned copies. Loaned/borrowed/wishlist not counted confirmed owned in v1 conservative scope.
3. Classify each declared edition: if valid edition identity and records, count distinct confirmed owned evidenced copy aliases; if none and explicit complete scope, zero confirmed owned record count, not proof absent in reality. Other states separated. Unknown or ambiguous evidence, duplicate ID or conflicting metadata hold affected edition and its count null. Missing copy ID known edition holds; truly empty input not a copy record.
4. Report edition results, overall assessed distinct owned copy count only for unheld editions, held editions and copy refs; no actual possession, title/content/art, value, external ISBN lookup, merge/delete or shopping recommendation.

## Suggested views (manual)

- Group Edition alias, compare separately supplied edition identity and normalized ISBN metadata; count distinct valid copy IDs, not repeated edition rows.
- Held view: same ISBN conflicting metadata, duplicate copy IDs or blank admin ID known logical edition.

## Synthetic example check

Six distinct edition aliases, ED1 assessed 2 confirmed owned, ED2 assessed 0 (wishlist), ED3–ED6 held. ISBN strings are fictional shape examples only (optional shape policy); no actual ISBN identity or checksum claim. Combined manual CSV requires separate edition register and complete snapshot, preserve repeated contradictory source rows for hold. Add a separately evidenced Edition-only row where no copy exists.

## Limits and privacy

- Use fictional aliases or authorized private record metadata only; never include real identities, bank/payment details, protected book or media contents, document text, PII, credentials or access links. Supplied reference is not independent verification.
- Read-only arithmetic or record comparison; no actual payments, purchases, contacts, files, account operations, OCR or external lookups. Do not claim financial/legal/retention/accessibility/compliance conclusions.

[Public comparator](https://www.etsy.com/listing/1328869894/book-tracker-book-inventory-spreadsheet) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
