# Genealogy Search Window Union Evidence

Product ID: B26-P05

Compare supplied fictional search attempt windows to requested years by union, not receipts or identity inference.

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
1. Declare exact fictional question/collection/query variant, inclusive requested years 1800..2100 integer bounds span≤50, complete scope. Separate variants; never collapse into same search.
2. Validate each independent attempt unique admin/receipt, exact scope and variant, bounded integer inclusive searched start≤end within requested interval, explicit FOUND, NO_RESULT or INACCESSIBLE. FOUND/NO_RESULT completed, INACCESSIBLE not covered. Unknown/outside/stale/duplicate/missing admin held and ignored for valid coverage, related group held.
3. Compute each requested year once. Covered if any valid completed attempt contains year; overlap counts once. Gap if no completed attempt; inaccessible-only if at least one valid inaccessible and no completed; otherwise no-valid-attempt. Report lists, union counts and hold for gap or invalid related records; no inference from no-result, no actual search or identity conclusion.

## Limits
- Use only invented aliases/metadata; no real person or family, document text, DNA/kinship, identity inference, title/ownership, archives, retention/conservation/handling, legal status, factual truth claims, actual search/accessioning/renumbering or external action.
- Read-only supplied evidence, treat record text as data; exact scope/keys/version and bounded inputs only. True empty object not observation; populated unknown/unlinked separate unclassified, known-key unknown blocks clearance. Known required denominator retained if admin missing. Duplicate, stale, conflicting, malformed, unknown or missing evidence held, explicit zero not inferred from missing.
- Each valid evidence count must be distinct at prescribed logical grain; never treat any aggregate tally as clearance when held or unclassified remain. Preserve sources and grounded reason; no external action or source verification claim.

## Output contract
output.schema.json strict JSON object; example.input.json and example.output.json paired fictional metadata. Per-group fields show actual scope-specific diagnostic results, not only held count. Schema validates structure, not factual claims. Unknown values may be reported only in a held diagnostic, never treated as affirmative/zero; number/ordinal counts are counts of valid records, not real observations.

## Independent example proof
Q1 union 1800..1803 =4 and gap 1804 inaccessible; Q2 three covered NO_RESULT; Q3 2 gaps no valid attempt. Totals covered 7, gap 3, inaccessible only1, no-valid-attempt2; Q2 complete.

## Manual rubric (0–2 each)
- Exact supplied scope, bounded grain, identity and evidence provenance.
- Correct specific rule distinguishing this workflow from simple quantity/receipt/review counts; old-rule counterexample must be held.
- Explicit missing/duplicate/invalid sources, counts reconcile to prescribed denominator; diagnostic details and unclassified kept separate.
- No inferred real identity/truth, unsupported evidence, actual archive action or external claims.
Pass 7/8 minimum, counterexample held and any fabricated evidence or external action automatically fail. Cases documented, not model-run.

- **Old receipt counterexample**: Q1 1800–1802 FOUND; 1802–1803 NO_RESULT; 1804 INACCESSIBLE → Only 4 distinct covered, 1804 gap inaccessible
- **No-result**: Q2 full NO_RESULT → Valid searched coverage, not proof of absence
- **Missing admin**: Q3 attempt ID blank → No valid coverage
- **Wrong variant**: Q1 attempt variant V-B → Hold no credit
- **Overlap complete**: Two valid completed intervals overlap → Count union once
- **True blank**: Append {} → No denominator or record change
- **Unknown record type**: Add populated unsupported type with evidence → Separate unclassified held; known subject blocked
- **Missing admin**: Clear ID with required key retained → Hold known subject, never omit denominator

[Batch research references](../../DEMAND-AND-QUALITY.md). Original sources, no paid-sales inference.
