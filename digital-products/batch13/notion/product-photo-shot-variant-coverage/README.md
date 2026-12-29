# Product Photo Shot Variant Coverage

Product ID: B13-N01

Compare declared product shots with supplied capture metadata; no images or actual capture claims.

**Workflow:** Set required keys → Match capture → Check asset reuse → Review coverage

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Shot ID | Text |
| Project alias | Text |
| Required version | Text |
| SKU alias | Text |
| Variant | Text |
| Angle | Text |
| Role | Text |
| Required? | Select |
| Capture version | Text |
| Capture state | Select |
| Asset alias | Text |
| Evidence ref | Text |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Define exact shot inventory: require project/version and complete unique shot key comprising SKU alias, variant, angle, role. Required vs optional explicitly labelled. Duplicate IDs or semantic key duplicates hold affected key; preserve distinct exact shot identity, no inferred angle list.
2. Match capture records: unique capture ID and evidence reference, matching project/version, shot key and explicit captured state with asset alias. One asset alias cannot satisfy multiple required angles/roles in this v1. Wrong version/SKU/variant, unknown outcome, absent capture evidence, duplicate/conflicts or reused asset hold affected keys. No image inspection or quality interpretation.
3. Classify each declared key: covered_recorded only exact captured metadata/evidence; not_captured_recorded only explicit documented not-captured; absent record in complete snapshot missing_record; ambiguous unknown or unapproved facts hold. Unexpected unmatched capture refs separate, do not increase coverage.
4. Count distinct required keys with complete inventory, covered / required incl holds; optional records separately excluded denominator. Zero/unknown denominator null, not ready. No actual image completion/quality, publishing or approval.

## Suggested views (manual)

- Filter Required then group Shot ID; compare exact declared semantic keys and evidence, count distinct mandatory keys not rows.
- Exception view: missing/hold/not captured; review same asset alias across required angles.

## Synthetic example check

Five required keys; one covered, one missing and three held, 20% recorded coverage. Optional Q5 excluded. The combined CSV uses a Requirement-only row for Q3; verify against an independent complete requirement list. Preserve duplicated capture rows for manual hold.

## Limits and privacy

- Use only fictional or authorized metadata aliases. No actual photographs, images, audio, video, subtitle text, copyrighted artwork, transcripts, identifying metadata, personal details or access links. No external retrieval or credentials.
- Read-only metadata review; never change files, resize/retime media, send, post, translate, or certify quality/compliance. Supplied references are unverified metadata facts, not proof physical files exist.

[Public comparator](https://www.notion.com/en-gb/templates/photography-shotlist) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
