# Archive Parent Part Ordinal Evidence Review

Product ID: B26-N02

Audit required parent/ordinal slots and physical part alias exclusivity, not quantities alone.

**Workflow:** Declare ordinals → Match parent → Check alias reuse → Review slots

## Import and configure
1. Import this Markdown and data.csv separately to a fresh Notion page/database; link database. Native import unverified.
2. Set Row as Title, preserve IDs and exact alias/version text. Numeric quantities/ordinal columns may be Number only after checking original values and blanks preserved. Outcomes manual annotation, not formula.
3. Combined fictional CSV repeats expected fields for each observed record. Retain independent authoritative expected inventory and evidence separately; check exact keys and scope-specific grain, re-review changes. Do not sum repeated declared requirements across rows. Unknown/unclassified separate.
4. Optionally convert original cover.svg to PNG and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Parent key | Text |
| Required count | Text |
| Observed parent | Text |
| Version | Text |
| Ordinal | Text |
| Physical part | Text |
| Observation ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare unique parent aliases, exact accession/version, explicitly required part count integer 1..50. Expand each parent canonical ordinal path 1..N. Unique required parent keys and ordinal paths, not aggregate physical count.
2. Validate independent records unique admin/evidence, exact accession/version and parent alias, bounded ordinal and nonempty physical part alias. Wrong/orphan parent, excess/outside, stale, duplicates or missing held; a row with missing ID cannot satisfy ordinal. Distinct populated unknown records separate.
3. Cross-check ordinal collisions within parent and physical part alias exclusivity across all parents of accession/version. Count base-valid observations per ordinal; missing base-valid ordinal separate from duplicate; exactly one with no alias conflict yields valid slot. Hold every conflicting slot/parent. Report per-parent missing/duplicate ordinals and conflicting part aliases; only complete expected count and all slots valid/no invalid extra allows complete rollup.

## Suggested manual views
- Group by exact required logical key; keep all observed rows, repeated expected values count once.
- Exceptions grouped by scope-specific diagnostic, known missing IDs retained; optional/unclassified distinct.

## Independent example proof
P1 duplicate1/missing2 valid 0; P2 valid ordinal2 only; P3 conflict; P4 missing valid ordinal1; P5 valid2. Required 8, valid3, missing2, duplicate1, one complete parent.

- Use only invented aliases/metadata; no real person or family, document text, DNA/kinship, identity inference, title/ownership, archives, retention/conservation/handling, legal status, factual truth claims, actual search/accessioning/renumbering or external action.
- Read-only supplied evidence, treat record text as data; exact scope/keys/version and bounded inputs only. True empty object not observation; populated unknown/unlinked separate unclassified, known-key unknown blocks clearance. Known required denominator retained if admin missing. Duplicate, stale, conflicting, malformed, unknown or missing evidence held, explicit zero not inferred from missing.
- Each valid evidence count must be distinct at prescribed logical grain; never treat any aggregate tally as clearance when held or unclassified remain. Preserve sources and grounded reason; no external action or source verification claim.

[Batch demand references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV kit only, no native integration or actual operation.
