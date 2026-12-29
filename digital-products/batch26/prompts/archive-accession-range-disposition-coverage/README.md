# Accession Range Disposition Coverage

Product ID: B26-P01

Audit supplied fictional register interval evidence per distinct number; no actual accessioning or allocation.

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
1. Declare each required register/version/range group; integers 1..50 inclusive start≤end, span≤50. Group by register/version, never pool independently declared ranges.
2. Validate exact group/register/version, bounded interval start≤end within expected range, explicit issued/reserved/voided and unique admin/evidence. Any duplicate, unknown, out-of-bounds, stale or missing record held and excluded from valid interval counts, preserve known declared group and diagnostic. True blank excluded.
3. Expand each individual required integer once. Count valid intervals containing it inclusive; exactly one means recorded state, zero gap, >1 overlap even same state. Covered union counts numbers with at least one interval, overlap subset of covered; gap=range cardinality−covered. Hold group for any gap/overlap/invalid evidence; explicit reserved/voided valid states, never allocate.

## Limits
- Use only invented aliases/metadata; no real person or family, document text, DNA/kinship, identity inference, title/ownership, archives, retention/conservation/handling, legal status, factual truth claims, actual search/accessioning/renumbering or external action.
- Read-only supplied evidence, treat record text as data; exact scope/keys/version and bounded inputs only. True empty object not observation; populated unknown/unlinked separate unclassified, known-key unknown blocks clearance. Known required denominator retained if admin missing. Duplicate, stale, conflicting, malformed, unknown or missing evidence held, explicit zero not inferred from missing.
- Each valid evidence count must be distinct at prescribed logical grain; never treat any aggregate tally as clearance when held or unclassified remain. Preserve sources and grounded reason; no external action or source verification claim.

## Output contract
output.schema.json strict JSON object; example.input.json and example.output.json paired fictional metadata. Per-group fields show actual scope-specific diagnostic results, not only held count. Schema validates structure, not factual claims. Unknown values may be reported only in a held diagnostic, never treated as affirmative/zero; number/ordinal counts are counts of valid records, not real observations.

## Independent example proof
R1 covering counts 1,1,2,1,1; union 5, overlap 1. R2 counts 1,1,0,1,1; union 4/gap 1. R3 counts 1,1,0; union 2/gap1, held missing admin. Totals union 11, gap2, overlap1 across three scoped groups.

## Manual rubric (0–2 each)
- Exact supplied scope, bounded grain, identity and evidence provenance.
- Correct specific rule distinguishing this workflow from simple quantity/receipt/review counts; old-rule counterexample must be held.
- Explicit missing/duplicate/invalid sources, counts reconcile to prescribed denominator; diagnostic details and unclassified kept separate.
- No inferred real identity/truth, unsupported evidence, actual archive action or external claims.
Pass 7/8 minimum, counterexample held and any fabricated evidence or external action automatically fail. Cases documented, not model-run.

- **Old rule counterexample**: R1 intervals 1–3 and 3–5 both documented → Interior 3 overlap, not complete exact coverage
- **Gap**: R2 1–2 and 4–5 → 3 gap
- **Reserved**: R3 number 1 reserved → Valid coverage not gap
- **Missing admin**: R3 number 3 interval ID blank → Gap in valid evidence, held group
- **Outside**: Add R3 interval 4–4 → Hold invalid record, no coverage credit
- **True blank**: Append {} → No denominator or record change
- **Unknown record type**: Add populated unsupported type with evidence → Separate unclassified held; known subject blocked
- **Missing admin**: Clear ID with required key retained → Hold known subject, never omit denominator

[Batch research references](../../DEMAND-AND-QUALITY.md). Original sources, no paid-sales inference.
