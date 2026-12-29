# Finding Aid Folder Version Crosswalk

Product ID: B26-P03

Compare declared old/new folder location metadata, current location and independently recorded prior-to-current link; no archive relocation.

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
1. Declare unique folder alias per collection, distinct old/new versions and explicit old/new series/box/slot positive integer 1..50. New location unique within collection/new version. Same ordinal across different box or version legitimate.
2. Validate one independent current location observation per key with unique admin/ref, exact collection/folder/new version and current series/box/slot. Explicit moved/unchanged. For moved require separate move record evidence ID, same folder/collection and exact old version/location and new version/location, agreeing with expected and independently observed current; unchanged explicitly no move record if same location. Do not derive link from current row.
3. Cross-check unique current locations by collection/version/full series/box/slot; competing current claims hold all affected keys. Correct final location with incorrect prior version/location held even if link receipt exists. Missing, stale, orphan, wrong scope, duplication or conflicting state hold known required keys; report moved/unchanged verified and distinct conflict refs, no actual archive action.

## Limits
- Use only invented aliases/metadata; no real person or family, document text, DNA/kinship, identity inference, title/ownership, archives, retention/conservation/handling, legal status, factual truth claims, actual search/accessioning/renumbering or external action.
- Read-only supplied evidence, treat record text as data; exact scope/keys/version and bounded inputs only. True empty object not observation; populated unknown/unlinked separate unclassified, known-key unknown blocks clearance. Known required denominator retained if admin missing. Duplicate, stale, conflicting, malformed, unknown or missing evidence held, explicit zero not inferred from missing.
- Each valid evidence count must be distinct at prescribed logical grain; never treat any aggregate tally as clearance when held or unclassified remain. Preserve sources and grounded reason; no external action or source verification claim.

## Output contract
output.schema.json strict JSON object; example.input.json and example.output.json paired fictional metadata. Per-group fields show actual scope-specific diagnostic results, not only held count. Schema validates structure, not factual claims. Unknown values may be reported only in a held diagnostic, never treated as affirmative/zero; number/ordinal counts are counts of valid records, not real observations.

## Independent example proof
F1 valid move, F3 valid unchanged; F2 wrong old box; F4/F5 duplicate current BOX-D/1; F6 missing ID. Two verified, 4 held.

## Manual rubric (0–2 each)
- Exact supplied scope, bounded grain, identity and evidence provenance.
- Correct specific rule distinguishing this workflow from simple quantity/receipt/review counts; old-rule counterexample must be held.
- Explicit missing/duplicate/invalid sources, counts reconcile to prescribed denominator; diagnostic details and unclassified kept separate.
- No inferred real identity/truth, unsupported evidence, actual archive action or external claims.
Pass 7/8 minimum, counterexample held and any fabricated evidence or external action automatically fail. Cases documented, not model-run.

- **Old rule counterexample**: F2 correct final BOX-B/2 but move prior BOX-Z/2 → Hold wrong old link
- **Unchanged**: F3 explicit unchanged no move evidence → Verified unchanged
- **Duplicate current slot**: F4/F5 both SER-B/BOX-D/1 → Hold both
- **Different box reuse**: F1 BOX-B/1 and F4 BOX-D/1 → No conflict
- **Missing admin**: F6 blank ID → Hold
- **True blank**: Append {} → No denominator or record change
- **Unknown record type**: Add populated unsupported type with evidence → Separate unclassified held; known subject blocked
- **Missing admin**: Clear ID with required key retained → Hold known subject, never omit denominator

[Batch research references](../../DEMAND-AND-QUALITY.md). Original sources, no paid-sales inference.
