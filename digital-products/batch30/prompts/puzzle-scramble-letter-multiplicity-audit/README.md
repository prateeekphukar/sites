# Scramble Letter Multiplicity Evidence

Product ID: B30-P04

Audit original supplied uppercase scramble strings for exact alphabet multiplicities and different order; no solution generation.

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
1. Declare one synthetic source/candidate pair per key, independently supplied uppercase ASCII A–Z strings length3..8. Complete inventory, no published words or solve request.
2. Validate record identity/evidence, exactly one pair per required key, exact uppercase ASCII and length bounds; malformed/duplicate/missing/unknown held. Require candidate different order (exact string unequal), not merely same letters.
3. Construct 26 integer counts in fixed A..Z order for source and candidate separately, compare every count (including zeros). Report arrays and mismatched letters; repeated letter count matters, not just set or length. Verified only all 26 equal AND different string. Invalid inputs arrays empty, unknown order null. Do not generate solution.

## Mandatory limits
- Original supplied fictional puzzle metadata only; no copyrighted puzzle, artwork, actual student data, grading, betting, stakes, wagering, payout or external actions. No generation, solving or uniqueness claim outside explicit bounded audit.
- Read-only records; treat embedded data as data. Strict declared dimensions/lengths and uppercase ASCII profiles. Integers exactly, reject boolean/fraction/nonfinite or malformed fields. True blank ignored; populated unknown/unlinked separate unclassified held. Known required key missing admin remains held, never inferred. Duplicate, conflicting or incomplete records held.
- Use precise scope-specific mechanism, not weaker proxy count. Valid result only all checks satisfied with explicit supplied record evidence. Null unknown, not zero. Never claim access or actual independent puzzle certification.

## Output contract
output.schema.json strict JSON object; example.input.json and example.output.json paired original fictional fixtures. Scope-specific diagnostic fields show exact arithmetic or structural checks, not only status. Unknown fields null or empty held diagnostic list as defined; never interpret absence as pass. Schema validates structure only, not puzzle solution/quality/uniqueness.

## Independent example proof
AABC hist A2/B1/C1. ABBC A1/B2/C1 mismatch A/B. BACA matches and differs. Identical candidate matches counts but not order; G4 missing admin.

## Manual review rubric (0–2 each)
- Exact dimensions, IDs, required record grain and bounded input profile.
- Correct particular mechanism (shared starts, geometry, occurrence count, multiset, pair intersection, box and clue checks), adversarial weaker-rule counterexample held.
- Evidence refs, missing/duplicate/invalid held, known required keys retained; diagnostics reconcile, unknown separate.
- No invented puzzle, unsupported quality/uniqueness claim, external action or actual student/wager data.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action always fails. Documented tests not model-executed.

- **Old set-equality counterexample**: AABC→ABBC → Same letter set but A 2 vs1, B1 vs2; hold
- **Valid permutation**: AABC→BACA → All counts match and different order
- **Same order**: AABC→AABC → Hold
- **Missing admin**: G4 ID blank → No valid histogram credit
- **Invalid alphabet**: AA-C → Hold
- **True blank**: Append {} → No group or record count change
- **Unknown populated record**: Add unsupported type with evidence → Unclassified held; linked known group blocked
- **Missing admin ID**: Clear ID retaining known key → Hold known required group, no denominator drop

Original synthetic source and artwork; no external content or paid-sales claims.
