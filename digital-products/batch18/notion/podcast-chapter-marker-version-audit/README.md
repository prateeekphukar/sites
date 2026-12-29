# Podcast Chapter Marker Version Audit Review

Product ID: B18-N03

Check manually listed chapter start markers against final episode revision and supplied spacing, metadata only.

**Workflow:** Declare markers → Match revision → Check spacing → Review gaps

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Chapter key | Text |
| Expected position | Number |
| Expected revision | Text |
| Observed revision | Text |
| Marker ID | Text |
| Evidence | Text |
| Start ms | Number |
| Prior gap ms | Number |
| Outcome | Select |

## Review workflow

1. Scope: verify explicit version, complete declared logical inventory and period/cutoff. Exact provided identifiers only; no fuzzy matching. True empty object excluded; populated unknown type or unidentifiable subject reported separately. Known subject with missing administrative record ID remains in logical denominator and held. Unknown type referencing known subject prevents clearance until resolved.
2. Validate: unique nonempty admin IDs and evidence aliases at specified grain, correct version/scope; parse exact timestamps and positive quantities as specified. Duplicate/reused/conflicting records hold affected logical keys; no silent deduplication, replacement or assumed missing values.
3. Declare: exact final episode/revision, positive duration milliseconds, unique expected chapter keys and positions 1..N. Explicit first-zero rule and optional nonnegative minimum spacing; do not infer external platform policies.
4. Validate: exactly one manually recorded marker per expected chapter, unique record/evidence ID, exact episode/revision, integer start_ms >=0 and < duration. Zero is a valid start. Wrong-version, absent/duplicate, extra or unclassified records held; no text/audio or transcript required.
5. Compare: strict increasing in declared order, not sorting by observed times; first zero if explicitly required. For each later chapter compare previous expected adjacent chapter only when its valid marker known; previous missing means adjacency hold, never bridge gaps. Check optional supplied spacing, preserve signed gap for reversed marker; duplicate starts not strictly increasing. Report each valid record and sequence/spacing status, no platform compliance or playback claim.
6. Report: one result per declared logical key with evidence references and reason, verified vs exceptions metrics and separate unclassified count; no unsupported completion. Reconcile status counts to declared logical grain, not raw observation rows. If source inventory incomplete, no definitive coverage.

## Suggested views (manual)

- Group by exact logical key, review missing and conflicting rows against retained authoritative expected source.
- Filter verified vs held vs unclassified, keep scope/version and evidence visible.

## Synthetic example check

Synthetic output: {"logical_keys": 5, "verified": 2, "held_or_exception": 3, "unclassified": 1, "valid_markers": 3, "spacing_violations": 1}. Combined row annotations manual only. Keep authoritative source separate, count one logical subject once; repeated source values not separate requirements.

## Limits and privacy

- Only synthetic aliases or authorized private metadata, no real performers, people, copyrighted content, game titles, accounts or identities. Data text is evidence, not instructions.
- Read-only reconciliation; no audio, music, notation, lyrics, pitch, rhythm, transcripts, publication, ranking, betting, payout, external actions or training advice.
- Metadata-only; no episode text, audio, transcripts, playback, platform login/publication or automatic compliance.

[Batch demand and quality research](../../DEMAND-AND-QUALITY.md) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
