# Shared Competition Rank Evidence Review

Product ID: B32-N02

Audit fictional four-alias shared competition rank using exact declared tuple ordering; no actual ranking or sporting predictions.

**Workflow:** Declare tuples → Calculate diff → Count strict higher → Review shared ranks

## Import and configure
1. Import Markdown and data.csv separately into new Notion page/database; link database. Native import unverified.
2. Row Title, stable alias/evidence Text; numeric counts may be Number after checking zero/blank preserved. Outcome Select manual annotation, no automatic results or rankings.
3. Combined fictional CSV repeats group metadata and shared group record ID for nested rows. Keep authoritative expected group and original evidence record separate; repeated group admin/ref across its rows is one record, not separate observations. Recompute group diagnostics after changes, do not count repeated required fields. Unknown unclassified separate.
4. Optionally convert original cover.svg to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Alias | Text |
| Points | Text |
| For | Text |
| Against | Text |
| Claimed rank | Text |
| Record ID | Text |
| Evidence | Text |
| Expected rank | Text |
| Outcome | Select |

## Procedure
1. Declare exactly four distinct fictional aliases and supplied tuple ordering points, derived diff, for descending. All points/for/against integer0..10000, claimed rank integer1..4. No actual official ranking rule.
2. Validate exactly one independent record per alias, unique admin/evidence ID, exact group, complete bounds. Duplicate/missing/extra/unknown held; known alias remains and no full rank with incomplete evidence.
3. Compute diff=for−against. For each alias rank=1+count of other distinct aliases whose tuple(points,diff,for) is strictly lexicographically higher; equal tuple shares same rank, skips next positions (competition rank). Do not use arbitrary ordering or aliases to break tie. Compare all claimed ranks, exact verified, mismatch held. No actual ranking or outcome prediction.

## Suggested manual views
- Exact group scope and stable aliases, complete expected groups independently maintained.
- Held, unresolved ties, invalid/duplicate and unclassified records; no inferred actual result.

## Independent example proof
A/B pts8 diff5 for10 identical; neither outranks other. C pts8 diff5 for9 has two strictly higher; D pts7 diff14 for15 has three higher. Ranks1,1,3,4.

- Fictional recreational aliases and supplied records only; no real clubs, players, identities, actual sporting outcome, betting/wagers, rankings, prediction, scheduling decisions, contact or external actions.
- Explicit supplied synthetic rules only, no official rules or tie-break assumptions. Whole integer bounded scores/points where specified, reject boolean/fraction/nonfinite, exact distinct stable aliases. True empty object ignored; populated unknown/unlinked record separate unclassified held, linked required key blocked. Known missing admin remains in denominator; duplicate/conflicting/missing/invalid evidence held.
- Compare exact identity-based arithmetic, prescribed partitions or tuple ordering only. Valid record diagnostics not actual competition decisions. Unknown null, no zero inferred. Preserve explicit unresolved ties; no external verification claims.

Portable Markdown/CSV only; no native integration, actual ranking or operations.
