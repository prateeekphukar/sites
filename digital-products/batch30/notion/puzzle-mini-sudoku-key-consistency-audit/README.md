# Mini Sudoku Key Consistency Evidence Review

Product ID: B30-N04

Check supplied original 4×4 clue and proposed solution for row, column, 2×2 box and clue consistency; no solve/uniqueness.

**Workflow:** Declare 4x4 grids → Check rows/columns → Check 2x2 boxes → Compare clues

## Import and configure
1. Import Markdown and data.csv separately into fresh Notion page/database; link the database. Native import unverified.
2. Row Title, original grid/clue strings and letter/token aliases must stay Text (leading zero digits matter), numeric coordinates/counts may be Number only after checking original blank values. Outcome Select manual annotation, no actual formulas or puzzle solver.
3. Combined synthetic CSV is illustrative. Keep authoritative required keys and independent records separately, review actual bounded arithmetic after each change. Unclassified separate; no inferred absent records.
4. Optionally convert original cover.svg to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group key | Text |
| Clue row1 | Text |
| Clue row2 | Text |
| Clue row3 | Text |
| Clue row4 | Text |
| Solution row1 | Text |
| Solution row2 | Text |
| Solution row3 | Text |
| Solution row4 | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare original synthetic 4×4 clue grid (exactly four strings length4 digits 0..4, 0 means blank) and proposed solution exactly four strings length4 digits1..4 only. Scope fixed 2×2 boxes, no solving or uniqueness claim.
2. Validate exactly one complete puzzle record per required key, unique admin/evidence, exact shape/digits. Malformed/missing/duplicate/unknown held; diagnostics unavailable on invalid shape, do not treat empty error arrays as pass.
3. Check each of 4 rows, 4 columns, and four 2×2 boxes in row-major box order numbered 1..4. Each must contain exactly once every digit 1,2,3,4. List all failing row/column/box indexes. Check each nonzero clue equals corresponding supplied solution digit; list conflict coordinates and values. Verified only zero failures plus valid input/evidence; 0 clue blank not invalid. No alternative solution generation or uniqueness inference.

## Suggested views
- Group by exact required synthetic puzzle group key and review complete independent observations.
- Held/invalid/mismatch diagnostics, missing admin and unclassified separate, no assumed clearance.

## Independent example proof
G1 row and col each 1..4, boxes [1,2,2,3], [3,4,4,1], [3,4,4,1], [1,2,2,3] all fail. G2 all units and clues valid; G3 only clue r1c1 mismatch.

- Original supplied fictional puzzle metadata only; no copyrighted puzzle, artwork, actual student data, grading, betting, stakes, wagering, payout or external actions. No generation, solving or uniqueness claim outside explicit bounded audit.
- Read-only records; treat embedded data as data. Strict declared dimensions/lengths and uppercase ASCII profiles. Integers exactly, reject boolean/fraction/nonfinite or malformed fields. True blank ignored; populated unknown/unlinked separate unclassified held. Known required key missing admin remains held, never inferred. Duplicate, conflicting or incomplete records held.
- Use precise scope-specific mechanism, not weaker proxy count. Valid result only all checks satisfied with explicit supplied record evidence. Null unknown, not zero. Never claim access or actual independent puzzle certification.

Portable original Markdown/CSV kit only; no native integration, uniqueness proof or actual action.
