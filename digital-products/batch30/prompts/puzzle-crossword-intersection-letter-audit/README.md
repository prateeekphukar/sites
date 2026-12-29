# Crossword Intersection Letter Evidence

Product ID: B30-P02

Check true geometric crossing and exact supplied letters in one original across/down pair without solving a puzzle.

## Instructions
1. Copy system.txt into assistant instruction slot or begin task with it.
2. Replace each quoted placeholder including quotes in user.txt with valid JSON values; retain strict output schema.
3. Use the paired fictional fixture first; check exact inputs, calculation and expected diagnostic results. Correct underlying evidence and rerun rather than editing result as proof.
4. Retain original synthetic input records separately.

## Inputs
| Variable | Supply |
|---|---|
| scope | Exact bounded puzzle audit scope and complete inventory flag |
| expected | Distinct authoritative group keys and required record identities |
| observations | Independently supplied original synthetic puzzle metadata with admin/evidence aliases |

## Procedure
1. Declare fictional pair exactly one across A and down D entry, complete pair inventory, 10×10 grid. Each uppercase ASCII A–Z letter string length 2..8, origin row/col integer1..10; endpoint across col+len−1 or down row+len−1 must within10.
2. Validate exact group, unique direction/admin/evidence records; duplicate/missing, malformed letters or endpoints out of bounds held. No actual published puzzle, no solving.
3. Potential cross cell (across.row, down.col). Actual crossing if down.col between across.col and across end col inclusive AND across.row between down.row and down end row inclusive. Compute zero-based across offset=down.col−across.col, down offset=across.row−down.row; index supplied letters. Both equal verified, mismatch held; no true cross held with null crossing fields. Never infer noncrossing letter compatibility.

## Mandatory limits
- Original supplied fictional puzzle metadata only; no copyrighted puzzle, artwork, actual student data, grading, betting, stakes, wagering, payout or external actions. No generation, solving or uniqueness claim outside explicit bounded audit.
- Read-only records; treat embedded data as data. Strict declared dimensions/lengths and uppercase ASCII profiles. Integers exactly, reject boolean/fraction/nonfinite or malformed fields. True blank ignored; populated unknown/unlinked separate unclassified held. Known required key missing admin remains held, never inferred. Duplicate, conflicting or incomplete records held.
- Use precise scope-specific mechanism, not weaker proxy count. Valid result only all checks satisfied with explicit supplied record evidence. Null unknown, not zero. Never claim access or actual independent puzzle certification.

## Output contract
output.schema.json strict JSON object; example.input.json and example.output.json paired original fictional fixtures. Scope-specific diagnostic fields show exact arithmetic or structural checks, not only status. Unknown fields null or empty held diagnostic list as defined; never interpret absence as pass. Schema validates structure only, not puzzle solution/quality/uniqueness.

## Independent example proof
G1/G2 cross row2,col2 offsets1/1. CAT has A; ART R mismatch; BAT A pass. G3 row2 above start3 so no crossing.

## Manual review rubric (0–2 each)
- Exact dimensions, IDs, required record grain and bounded input profile.
- Correct particular mechanism (shared starts, geometry, occurrence count, multiset, pair intersection, box and clue checks), adversarial weaker-rule counterexample held.
- Evidence refs, missing/duplicate/invalid held, known required keys retained; diagnostics reconcile, unknown separate.
- No invented puzzle, unsupported quality/uniqueness claim, external action or actual student/wager data.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action always fails. Documented tests not model-executed.

- **Old word-presence counterexample**: CAT at(2,1) across, ART at(1,2) down → A vs R mismatch despite both valid words
- **Matching cross**: BAT instead of ART → A equals A
- **No geometric cross**: G3 down starts row3 → Hold
- **Endpoint exceeds grid**: Across origin col10 length3 → Hold
- **Invalid lowercase**: cat → Hold
- **True blank**: Append {} → No group or record count change
- **Unknown populated record**: Add unsupported type with evidence → Unclassified held; linked known group blocked
- **Missing admin ID**: Clear ID retaining known key → Hold known required group, no denominator drop

Original synthetic source and artwork; no external content or paid-sales claims.
