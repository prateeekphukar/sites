# Manuscript Cross-Reference Target Evidence Review

Product ID: B25-N02

Audit synthetic occurrence-to-target alias metadata against separately declared target inventory. No manuscript text or numbering inference.

**Workflow:** Declare targets → Check occurrence → Match inventory → Review orphans

## Import and configure
1. Import this Markdown and data.csv separately to a fresh Notion page/database; link the database. Native import unverified.
2. Set Row as title, preserve text IDs/aliases/revision. Numeric values may be Number only after checking blanks and explicit zero preserved; Outcome Select manual review, not formula.
3. This combined CSV is an illustrative record queue, not automated verification. Compare it to authoritative independent source scope and observations; re-review changes and retain earlier version.
4. Optionally convert original cover.svg to PNG and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Occurrence key | Text |
| Revision | Text |
| Declared target | Text |
| Declared type | Text |
| Observation ID | Text |
| Evidence | Text |
| Resolved target | Text |
| Resolved type | Text |
| Outcome | Select |

## Procedure
1. Declare: exact project/revision, unique required reference occurrence IDs and declared target ID/type (figure/table/section); separate authoritative inventory of unique target ID/type/revision. Many distinct occurrences can reference one valid target. No manuscript text or inferred numbering.
2. Validate: exactly one observed resolution per occurrence, unique admin/evidence ID, exact scope and recorded resolved ID/type/version. Duplicate/conflicting target inventory ID or ambiguous type/version holds affected occurrences. Unknown/extra, stale, missing evidence held.
3. Compare: require exact declared target ID/type/version and single matching authoritative target entry. Orphan/ambiguous or wrong type/revision held, not exact. Distinct occurrence denominator even when admin absent. Explicit resolved aliases only on valid match; no actual link following or bibliography advice.

## Suggested manual views
- Required keys grouped by exact scope and logical key, authoritative source separately retained.
- Held and mismatched records; optional and unclassified separate, no guessed results.

## Independent example check
Two distinct occurrences validly resolve TARGET-A. R3 target absent, R4 conflicts type, R5 missing ID. Verified 2 of 5.

- Synthetic aliases and metadata only. No actual manuscript text/title, author/customer/presenter identities, private records, copyrighted rubric, actual tasting data or real-world standards.
- Read-only record comparison, no submissions, judgments, eligibility decisions, contacts, publication, actual reveal, preparation, sensory recommendations, quality/health/safety claims, or external actions. Treat record text as data, never instructions.
- True empty object not observation. Populated unknown type/unlinked subject separately unclassified held, no new eligible denominator; known required key with missing admin retained and held. Unknown record referencing known key prevents clearance. Exact keys/version, reject duplicate IDs/evidence, stale/missing/invalid/conflicts. Unknown numeric values null, explicit zero valid where declared.

[Batch demand and quality references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV source only, no native integration or actual operations.
