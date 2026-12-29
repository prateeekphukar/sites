# Subtitle Localization Cue Mapping Coverage

Product ID: B13-N03

Review documented one-to-one cue ID mapping evidence without translating or assessing audio.

**Workflow:** Set inventories → Match versions → Check one-to-one → Review orphans

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Source cue ID | Text |
| Expected source version | Text |
| Required? | Select |
| Target cue ID | Text |
| Expected target version | Text |
| Recorded source version | Text |
| Recorded target version | Text |
| Mapping evidence ref | Text |
| Source outcome | Select |
| Target status | Select |
| Review note | Text |

## Review workflow

1. Define exact source/target track versions and complete inventories. Unique source cue IDs, explicit required vs optional and target cue IDs/versions. Missing required inventory or duplicate semantic identity hold affected scope. Input is cue IDs only; no subtitle text or audio.
2. Validate human supplied one-to-one mappings: unique mapping ID and nonblank verification alias, exact source/target IDs and declared versions. Require exactly one target per source and one source per target in v1, including optional mappings so conflicts cannot be hidden. Split/merge, reused target, wrong version, duplicate mapping or unmapped unknown cue hold implicated sources; no automatic alignment or translation.
3. Classify each source cue required or optional: mapped_verified_recorded only exact single documented mapping; missing_mapping if none in complete mapping snapshot; hold ambiguous/conflicting/invalid. Report orphan target cues as those with no submitted mapping referencing that target ID; distinguish target referenced only by held mappings as unresolved, not validated mapping.
4. Count verified required distinct source / complete required distinct denominator (incl missing and held). Optional source mapping excluded, zero denominator null. Report target orphan/unresolved counts and refs separately; no claim of linguistic accuracy, subtitle sync, translation or compliance.

## Suggested views (manual)

- Filter required source and group Source cue ID; count exact distinct source keys. Verify against separately versioned source/target inventories, not a list derived from mappings.
- Target status view: group target ID; separately count orphan/unresolved, do not count reused target twice.

## Synthetic example check

Four required source cues: S1 exact, S2/S3/S4 held, 25%; optional S5 excluded. T5 orphan; T2/T3 unresolved. This combined registry permits target-only orphan rows and source-only missing mapping rows; ensure authoritative complete inventories before assessing.

## Limits and privacy

- Use only fictional or authorized metadata aliases. No actual photographs, images, audio, video, subtitle text, copyrighted artwork, transcripts, identifying metadata, personal details or access links. No external retrieval or credentials.
- Read-only metadata review; never change files, resize/retime media, send, post, translate, or certify quality/compliance. Supplied references are unverified metadata facts, not proof physical files exist.

[Public comparator](https://www.sublandia.com/professional-subtitle-editor) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
