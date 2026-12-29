# Mini Sudoku Key Consistency Evidence

Product ID: B30-P06

Check supplied original 4×4 clue and proposed solution for row, column, 2×2 box and clue consistency; no solve/uniqueness.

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
1. Declare original synthetic 4×4 clue grid (exactly four strings length4 digits 0..4, 0 means blank) and proposed solution exactly four strings length4 digits1..4 only. Scope fixed 2×2 boxes, no solving or uniqueness claim.
2. Validate exactly one complete puzzle record per required key, unique admin/evidence, exact shape/digits. Malformed/missing/duplicate/unknown held; diagnostics unavailable on invalid shape, do not treat empty error arrays as pass.
3. Check each of 4 rows, 4 columns, and four 2×2 boxes in row-major box order numbered 1..4. Each must contain exactly once every digit 1,2,3,4. List all failing row/column/box indexes. Check each nonzero clue equals corresponding supplied solution digit; list conflict coordinates and values. Verified only zero failures plus valid input/evidence; 0 clue blank not invalid. No alternative solution generation or uniqueness inference.

## Mandatory limits
- Original supplied fictional puzzle metadata only; no copyrighted puzzle, artwork, actual student data, grading, betting, stakes, wagering, payout or external actions. No generation, solving or uniqueness claim outside explicit bounded audit.
- Read-only records; treat embedded data as data. Strict declared dimensions/lengths and uppercase ASCII profiles. Integers exactly, reject boolean/fraction/nonfinite or malformed fields. True blank ignored; populated unknown/unlinked separate unclassified held. Known required key missing admin remains held, never inferred. Duplicate, conflicting or incomplete records held.
- Use precise scope-specific mechanism, not weaker proxy count. Valid result only all checks satisfied with explicit supplied record evidence. Null unknown, not zero. Never claim access or actual independent puzzle certification.

## Output contract
output.schema.json strict JSON object; example.input.json and example.output.json paired original fictional fixtures. Scope-specific diagnostic fields show exact arithmetic or structural checks, not only status. Unknown fields null or empty held diagnostic list as defined; never interpret absence as pass. Schema validates structure only, not puzzle solution/quality/uniqueness.

## Independent example proof
G1 row and col each 1..4, boxes [1,2,2,3], [3,4,4,1], [3,4,4,1], [1,2,2,3] all fail. G2 all units and clues valid; G3 only clue r1c1 mismatch.

## Manual review rubric (0–2 each)
- Exact dimensions, IDs, required record grain and bounded input profile.
- Correct particular mechanism (shared starts, geometry, occurrence count, multiset, pair intersection, box and clue checks), adversarial weaker-rule counterexample held.
- Evidence refs, missing/duplicate/invalid held, known required keys retained; diagnostics reconcile, unknown separate.
- No invented puzzle, unsupported quality/uniqueness claim, external action or actual student/wager data.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action always fails. Documented tests not model-executed.

- **Old Latin-square counterexample**: 1234/2341/3412/4123 → Rows/cols valid, all boxes fail
- **Valid key**: 1234/3412/2143/4321 and compatible clue → Pass
- **Clue mismatch**: G3 clue row1,col1=2 → Hold despite valid boxes
- **Zero solution**: Replace solution digit with0 → Hold input
- **Wrong shape**: 3 rows → Hold
- **True blank**: Append {} → No group or record count change
- **Unknown populated record**: Add unsupported type with evidence → Unclassified held; linked known group blocked
- **Missing admin ID**: Clear ID retaining known key → Hold known required group, no denominator drop

Original synthetic source and artwork; no external content or paid-sales claims.
