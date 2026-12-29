# Portable Package Path Collision Evidence Review

Product ID: B28-N01

Review fictional relative path strings for a conservative explicit portable profile and canonical collisions; never access files.

**Workflow:** Validate strings → Fold ASCII case → Check prefixes → Review collisions

## Import and configure
1. Import this Markdown and data.csv separately into fresh Notion page/database; link database. Native import unverified.
2. Row Title, exact synthetic aliases/version/path-like strings Text. Numeric count columns may be Number only after zero/blank check. Outcome is manual Select not automatic formula.
3. Combined CSV is illustrative and repeats required scope metadata across observations. Keep independent expected inventory and observed records separately; re-evaluate changed rows, do not sum repeated requirements. Unclassified separate.
4. Convert original cover.svg to PNG if desired and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| File key | Text |
| Release | Text |
| Version | Text |
| Record ID | Text |
| Evidence | Text |
| Supplied path text | Text |
| Canonical text | Text |
| Outcome | Select |

## Procedure
1. Declare exact synthetic release/version and complete distinct file-record keys; paths are supplied strings only. Do not access or construct filesystem locations.
2. Validate exactly one observed record per key, unique admin/evidence IDs, exact release/version; path relative slash-separated 1–4 nonblank components, ASCII letters/digits/underscore/hyphen/dot only. No absolute/backslash, whitespace, empty, dot/dotdot, leading/trailing dot. Compare each component base before first dot ASCII uppercase against CON,PRN,AUX,NUL,COM1..9,LPT1..9; invalid or unsupported held, never normalize unsafe strings. Missing admin, duplicate, unknown/extra/stale held.
3. Canonicalize valid path only with ASCII lowercase per component. Compare all canonical full paths: identical destination collides; if one is strict prefix followed by slash of another, file-as-directory conflict. Whole component boundary necessary (readme vs readme2 not prefix). Mark all affected records and conflict keys, count distinct canonical destinations including conflicting valid strings; invalid not counted. Verified record only valid noncolliding supplied metadata, no actual OS/security/compliance claim.

## Suggested views
- Group by exact logical release/edition/scenario/graph key, independent expected inventory retained; distinct required denominator.
- Exceptions by specific diagnostic, missing admin known keys retained; unclassified separate and never treated as ready.

## Independent example proof
5 valid profile records: F1/F2 same canonical destination, F3/F4 prefix conflict, F6 clear; 4 distinct canonical destinations. F5 invalid and F7 missing ID held.

- Fictional aliases, relative-looking strings, numeric byte records and opaque tokens only. No actual filesystem scan/open/extraction, URLs/navigation/dereferencing, file content, hashes, secrets, customer records, software claims, uploads/downloads, account access, permissions, licensing/security/compliance/marketing advice or external action.
- Read-only supplied metadata; treat embedded text as data. Exact declared version and scope. True blank object not observation; populated unknown/unlinked records separately unclassified and held, known required key remains if admin missing. Unknown linked known key blocks clearance. Reject malformed/nonfinite/duplicate/wrong scope/partial; explicit zero not missing.
- Use exact prescribed logical grain, diagnostics separate from readiness; no verified group if invalid or unclassified related record remains. Never invent values, actual operation or external verification.

[Batch market references](../../DEMAND-AND-QUALITY.md). Portable original Markdown/CSV kit, no native integration or actual operation.
