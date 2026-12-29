# Genealogy Search Window Union Evidence Review

Product ID: B26-N04

Compare supplied fictional search attempt windows to requested years by union, not receipts or identity inference.

**Workflow:** Declare years → Check attempts → Union coverage → Review gaps

## Import and configure
1. Import this Markdown and data.csv separately to a fresh Notion page/database; link database. Native import unverified.
2. Set Row as Title, preserve IDs and exact alias/version text. Numeric quantities/ordinal columns may be Number only after checking original values and blanks preserved. Outcomes manual annotation, not formula.
3. Combined fictional CSV repeats expected fields for each observed record. Retain independent authoritative expected inventory and evidence separately; check exact keys and scope-specific grain, re-review changes. Do not sum repeated declared requirements across rows. Unknown/unclassified separate.
4. Optionally convert original cover.svg to PNG and upload as page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Window key | Text |
| Question | Text |
| Collection | Text |
| Variant | Text |
| Requested start | Text |
| Requested end | Text |
| Attempt ID | Text |
| Receipt | Text |
| Searched start | Text |
| Searched end | Text |
| Outcome recorded | Select |
| Review outcome | Select |

## Procedure
1. Declare exact fictional question/collection/query variant, inclusive requested years 1800..2100 integer bounds span≤50, complete scope. Separate variants; never collapse into same search.
2. Validate each independent attempt unique admin/receipt, exact scope and variant, bounded integer inclusive searched start≤end within requested interval, explicit FOUND, NO_RESULT or INACCESSIBLE. FOUND/NO_RESULT completed, INACCESSIBLE not covered. Unknown/outside/stale/duplicate/missing admin held and ignored for valid coverage, related group held.
3. Compute each requested year once. Covered if any valid completed attempt contains year; overlap counts once. Gap if no completed attempt; inaccessible-only if at least one valid inaccessible and no completed; otherwise no-valid-attempt. Report lists, union counts and hold for gap or invalid related records; no inference from no-result, no actual search or identity conclusion.

## Suggested manual views
- Group by exact required logical key; keep all observed rows, repeated expected values count once.
- Exceptions grouped by scope-specific diagnostic, known missing IDs retained; optional/unclassified distinct.

## Independent example proof
Q1 union 1800..1803 =4 and gap 1804 inaccessible; Q2 three covered NO_RESULT; Q3 2 gaps no valid attempt. Totals covered 7, gap 3, inaccessible only1, no-valid-attempt2; Q2 complete.

- Use only invented aliases/metadata; no real person or family, document text, DNA/kinship, identity inference, title/ownership, archives, retention/conservation/handling, legal status, factual truth claims, actual search/accessioning/renumbering or external action.
- Read-only supplied evidence, treat record text as data; exact scope/keys/version and bounded inputs only. True empty object not observation; populated unknown/unlinked separate unclassified, known-key unknown blocks clearance. Known required denominator retained if admin missing. Duplicate, stale, conflicting, malformed, unknown or missing evidence held, explicit zero not inferred from missing.
- Each valid evidence count must be distinct at prescribed logical grain; never treat any aggregate tally as clearance when held or unclassified remain. Preserve sources and grounded reason; no external action or source verification claim.

[Batch demand references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV kit only, no native integration or actual operation.
