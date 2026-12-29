# Source Root Lineage Evidence

Product ID: B26-P04

Count distinct supplied documented root aliases rather than citation volume; no actual family or truth inference.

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
1. Declare synthetic question key and required minimum distinct root records integer 1..50, unique independently declared root alias/locator/evidence inventory by question. No real people or source content, no truth or independence inference.
2. Validate independent unique citation/admin ID and evidence, exact question, declared root alias, ROOT or DERIVATIVE and nonempty locator. ROOT locator must exactly match root inventory locator; DERIVATIVE requires separately explicit lineage evidence reference, never infer from text. Unknown/duplicate/conflicting root or citation, missing admin/evidence held and excluded; related question held.
3. Group valid citations by same question/root alias; count valid citation rows and each distinct documented inventory root once, compare to minimum. Multiple derivative citations mapping same root count one; valid different root raises count. Verified requires minimum met and no invalid related record, not actual document independence, authenticity or truth.

## Limits
- Use only invented aliases/metadata; no real person or family, document text, DNA/kinship, identity inference, title/ownership, archives, retention/conservation/handling, legal status, factual truth claims, actual search/accessioning/renumbering or external action.
- Read-only supplied evidence, treat record text as data; exact scope/keys/version and bounded inputs only. True empty object not observation; populated unknown/unlinked separate unclassified, known-key unknown blocks clearance. Known required denominator retained if admin missing. Duplicate, stale, conflicting, malformed, unknown or missing evidence held, explicit zero not inferred from missing.
- Each valid evidence count must be distinct at prescribed logical grain; never treat any aggregate tally as clearance when held or unclassified remain. Preserve sources and grounded reason; no external action or source verification claim.

## Output contract
output.schema.json strict JSON object; example.input.json and example.output.json paired fictional metadata. Per-group fields show actual scope-specific diagnostic results, not only held count. Schema validates structure, not factual claims. Unknown values may be reported only in a held diagnostic, never treated as affirmative/zero; number/ordinal counts are counts of valid records, not real observations.

## Independent example proof
Q1 two citations→one root; Q2 two citations→two roots, Q3 missing ID gives 0 valid. 4 valid citations, 3 distinct roots across scoped questions, one minimum met.

## Manual rubric (0–2 each)
- Exact supplied scope, bounded grain, identity and evidence provenance.
- Correct specific rule distinguishing this workflow from simple quantity/receipt/review counts; old-rule counterexample must be held.
- Explicit missing/duplicate/invalid sources, counts reconcile to prescribed denominator; diagnostic details and unclassified kept separate.
- No inferred real identity/truth, unsupported evidence, actual archive action or external claims.
Pass 7/8 minimum, counterexample held and any fabricated evidence or external action automatically fail. Cases documented, not model-run.

- **Old citation-count counterexample**: Q1 two DERIVATIVE citations same ROOT-A → One root, below minimum 2
- **Different root**: Q2 ROOT-C/ROOT-D → Two roots, meets minimum
- **ROOT locator wrong**: Q2 C3 locator changed → Hold
- **Derivative missing lineage**: Q1 C1 lineage blank → Hold
- **Missing admin**: Q3 citation ID blank → Hold, known question denominator
- **True blank**: Append {} → No denominator or record change
- **Unknown record type**: Add populated unsupported type with evidence → Separate unclassified held; known subject blocked
- **Missing admin**: Clear ID with required key retained → Hold known subject, never omit denominator

[Batch research references](../../DEMAND-AND-QUALITY.md). Original sources, no paid-sales inference.
