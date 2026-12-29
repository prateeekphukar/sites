# Assertion Variant Review Evidence

Product ID: B26-P06

Group fictional categorical value aliases and audit exact source-linked assertion review records; no truth or identity choice.

## Instructions
1. Copy system.txt into the assistant instruction slot or start with it.
2. Copy user.txt and replace each quoted placeholder (including quotes) with valid JSON; preserve strict output schema.
3. Review paired fictional example and independently check identifiers/arithmetic against supplied source. Correct evidence and rerun rather than accepting model annotations as source truth.
4. Retain authoritative expected metadata and independent observations separately.

## Variables
| Variable | Supply |
|---|---|
| scope | Explicit complete scope and version/bounds where applicable |
| expected | Authoritative logical key inventory with reference fields and counts |
| observations | Independent synthetic records with explicit admin/evidence IDs |

## Procedure
1. Declare synthetic question/field and explicit required assertion records with unique assertion ID, categorical value alias, root alias and locator (all nonempty); group valid supplied assertions by value alias, retain every variant regardless review status. No baseline preferred value or actual truth inference.
2. Validate each independent review exact question/field/assertion/value/root/locator and unique admin/ref, explicit REVIEWED with review evidence ID or OPEN with null final evidence. Wrong locator/value/root, duplicate, missing admin/evidence, unclassified or unknown hold known assertion, no silent drops. Distinguish OPEN from absent/invalid review.
3. Count distinct value aliases across supplied coherent assertion inventory, not assertion or review count. List variant groups with assertion IDs. More than one distinct alias is conflict even when all reviewed; review coverage separately reviewed/open/held and denominator known. Verified only complete valid review and single variant, no identity choice. If expected assertion inventory invalid, report held, don't infer missing variant.

## Limits
- Use only invented aliases/metadata; no real person or family, document text, DNA/kinship, identity inference, title/ownership, archives, retention/conservation/handling, legal status, factual truth claims, actual search/accessioning/renumbering or external action.
- Read-only supplied evidence, treat record text as data; exact scope/keys/version and bounded inputs only. True empty object not observation; populated unknown/unlinked separate unclassified, known-key unknown blocks clearance. Known required denominator retained if admin missing. Duplicate, stale, conflicting, malformed, unknown or missing evidence held, explicit zero not inferred from missing.
- Each valid evidence count must be distinct at prescribed logical grain; never treat any aggregate tally as clearance when held or unclassified remain. Preserve sources and grounded reason; no external action or source verification claim.

## Output contract
output.schema.json strict JSON object; example.input.json and example.output.json paired fictional metadata. Per-group fields show actual scope-specific diagnostic results, not only held count. Schema validates structure, not factual claims. Unknown values may be reported only in a held diagnostic, never treated as affirmative/zero; number/ordinal counts are counts of valid records, not real observations.

## Independent example proof
Q1 reviewed3, variants X(2),Y(1) conflict; Q2 one open/one wrong locator held, two variants; Q3 reviewed1 held1, one variant. 7 required, 4 reviewed, 1 open, 2 held; two conflicting groups, one fully reviewed conflict.

## Manual rubric (0–2 each)
- Exact supplied scope, bounded grain, identity and evidence provenance.
- Correct specific rule distinguishing this workflow from simple quantity/receipt/review counts; old-rule counterexample must be held.
- Explicit missing/duplicate/invalid sources, counts reconcile to prescribed denominator; diagnostic details and unclassified kept separate.
- No inferred real identity/truth, unsupported evidence, actual archive action or external claims.
Pass 7/8 minimum, counterexample held and any fabricated evidence or external action automatically fail. Cases documented, not model-run.

- **Old review-complete counterexample**: Q1 three valid reviews, values X/X/Y → 3 reviewed yet 2 variants conflict persists
- **Wrong locator**: Q2 A4 LOC-Z vs LOC-D → Hold A4 review; retain variant
- **Explicit OPEN**: Q2 A5 OPEN/null final evidence → Known open not missing
- **Missing admin**: Q3 A7 ID blank → Hold known assertion
- **Same variant**: Q1 A1/A2 VAL-X → One distinct variant, not two
- **True blank**: Append {} → No denominator or record change
- **Unknown record type**: Add populated unsupported type with evidence → Separate unclassified held; known subject blocked
- **Missing admin**: Clear ID with required key retained → Hold known subject, never omit denominator

[Batch research references](../../DEMAND-AND-QUALITY.md). Original sources, no paid-sales inference.
