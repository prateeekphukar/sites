# Photo Selected Export Variant Reconciliation

Product ID: B13-N02

Compare approved version and required rendition against observed metadata aliases without file operations.

**Workflow:** Set rendition → Match source → Check pixels → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Requirement ID | Text |
| Source alias | Text |
| Required source version | Text |
| Approval ref | Text |
| Rendition key | Text |
| Expected format | Text |
| Expected width px | Number |
| Expected height px | Number |
| Observed version | Text |
| Observed format | Text |
| Observed width px | Number |
| Observed height px | Number |
| Evidence ref | Text |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Validate selection register: require unique approved source asset alias/version, approval ref and exact rendition requirement key, file format and positive integer width/height pixels. This v1 exact pixels only, no tolerance. Unknown source approval or conflicting duplicate requirement holds; do not infer approval.
2. Match export metadata: one unique export metadata record ID per exact asset/rendition key, observed source version, approval lineage, format and pixel dimensions, verification evidence ref. Accept only supplied record with explicit source linkage. Missing in complete snapshot is missing_record. Extra and mismatched source/version/format/dimensions/duplicate evidence are held; flag unmatched refs separately. Never open or modify actual files.
3. Compare all attributes: format exact declared enum or documented canonical alias; dimensions exact directional values, no transpose/resize assumption. Valid matching = matched_recorded; conflicts = hold, missing = missing_record. Duplicate records for one expected rendition hold even if metadata equal, unless independently reconciled before review.
4. Report distinct expected variants and matched fraction if complete positive denominator; extras not counted in expected denominator, list separately. No physical file delivery, quality, export operation, or publishing.

## Suggested views (manual)

- Group exact requirement ID and approved source version; count distinct expected variants, exclude unexpected-only rows.
- Exception view: duplicate, missing and held; verify against separately approved requirements, no action on actual files.

## Synthetic example check

Four expected variant IDs, 1 matched, 1 missing and 2 held; 25%. E5 unexpected not counted in denominator. Combined CSV uses expected-only row for missing export metadata and unexpected-only row for extra, preserve duplicate observations for hold.

## Limits and privacy

- Use only fictional or authorized metadata aliases. No actual photographs, images, audio, video, subtitle text, copyrighted artwork, transcripts, identifying metadata, personal details or access links. No external retrieval or credentials.
- Read-only metadata review; never change files, resize/retime media, send, post, translate, or certify quality/compliance. Supplied references are unverified metadata facts, not proof physical files exist.

[Public comparator](https://libertybound0.gumroad.com/l/photo-booking-pack) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
