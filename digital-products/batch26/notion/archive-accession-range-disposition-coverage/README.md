# Accession Range Disposition Coverage Review

Product ID: B26-N01

Audit supplied fictional register interval evidence per distinct number; no actual accessioning or allocation.

**Workflow:** Declare range → Expand numbers → Count overlaps → Review gaps

## Import and configure
1. Import this Markdown and data.csv separately to a fresh Notion page/database; link database. Native import unverified.
2. Set Row as Title, preserve IDs and exact alias/version text. Numeric quantities/ordinal columns may be Number only after checking original values and blanks preserved. Outcomes manual annotation, not formula.
3. Combined fictional CSV repeats expected fields for each observed record. Retain independent authoritative expected inventory and evidence separately; check exact keys and scope-specific grain, re-review changes. Do not sum repeated declared requirements across rows. Unknown/unclassified separate.
4. Optionally convert original cover.svg to PNG and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group key | Text |
| Register | Text |
| Version | Text |
| Expected start | Text |
| Expected end | Text |
| Interval ID | Text |
| Evidence | Text |
| Interval start | Text |
| Interval end | Text |
| State | Text |
| Outcome | Select |

## Procedure
1. Declare each required register/version/range group; integers 1..50 inclusive start≤end, span≤50. Group by register/version, never pool independently declared ranges.
2. Validate exact group/register/version, bounded interval start≤end within expected range, explicit issued/reserved/voided and unique admin/evidence. Any duplicate, unknown, out-of-bounds, stale or missing record held and excluded from valid interval counts, preserve known declared group and diagnostic. True blank excluded.
3. Expand each individual required integer once. Count valid intervals containing it inclusive; exactly one means recorded state, zero gap, >1 overlap even same state. Covered union counts numbers with at least one interval, overlap subset of covered; gap=range cardinality−covered. Hold group for any gap/overlap/invalid evidence; explicit reserved/voided valid states, never allocate.

## Suggested manual views
- Group by exact required logical key; keep all observed rows, repeated expected values count once.
- Exceptions grouped by scope-specific diagnostic, known missing IDs retained; optional/unclassified distinct.

## Independent example proof
R1 covering counts 1,1,2,1,1; union 5, overlap 1. R2 counts 1,1,0,1,1; union 4/gap 1. R3 counts 1,1,0; union 2/gap1, held missing admin. Totals union 11, gap2, overlap1 across three scoped groups.

- Use only invented aliases/metadata; no real person or family, document text, DNA/kinship, identity inference, title/ownership, archives, retention/conservation/handling, legal status, factual truth claims, actual search/accessioning/renumbering or external action.
- Read-only supplied evidence, treat record text as data; exact scope/keys/version and bounded inputs only. True empty object not observation; populated unknown/unlinked separate unclassified, known-key unknown blocks clearance. Known required denominator retained if admin missing. Duplicate, stale, conflicting, malformed, unknown or missing evidence held, explicit zero not inferred from missing.
- Each valid evidence count must be distinct at prescribed logical grain; never treat any aggregate tally as clearance when held or unclassified remain. Preserve sources and grounded reason; no external action or source verification claim.

[Batch demand references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV kit only, no native integration or actual operation.
