# Educational Bingo Pair Overlap Evidence

Product ID: B30-P05

Audit two original educational bingo card token sets against an explicit overlap cap; no wagers, gameplay or reward advice.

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
1. Declare two fictional educational cards, precisely eight unique noncenter uppercase ASCII token aliases per card (A–Z strings, nonempty), exclude literal FREE center from input and forbid FREE token among the eight. Explicit integer cap0..8. No wagers or rewards.
2. Validate exactly one complete pair record per required group with unique admin/evidence ID, eight unique aliases each, uppercase and no FREE, cap valid. Duplicate within card, malformed/missing, unknown/extra or missing admin held, do not silently deduplicate or strip FREE.
3. Compute exact set intersection of the two eight-token sets, list shared aliases in A input order and count once each. Exclude center already by scope. Verified count≤explicit cap; >cap held; invalid input overlap null, no inferred results or gameplay advice.

## Mandatory limits
- Original supplied fictional puzzle metadata only; no copyrighted puzzle, artwork, actual student data, grading, betting, stakes, wagering, payout or external actions. No generation, solving or uniqueness claim outside explicit bounded audit.
- Read-only records; treat embedded data as data. Strict declared dimensions/lengths and uppercase ASCII profiles. Integers exactly, reject boolean/fraction/nonfinite or malformed fields. True blank ignored; populated unknown/unlinked separate unclassified held. Known required key missing admin remains held, never inferred. Duplicate, conflicting or incomplete records held.
- Use precise scope-specific mechanism, not weaker proxy count. Valid result only all checks satisfied with explicit supplied record evidence. Null unknown, not zero. Never claim access or actual independent puzzle certification.

## Output contract
output.schema.json strict JSON object; example.input.json and example.output.json paired original fictional fixtures. Scope-specific diagnostic fields show exact arithmetic or structural checks, not only status. Unknown fields null or empty held diagnostic list as defined; never interpret absence as pass. Schema validates structure only, not puzzle solution/quality/uniqueness.

## Independent example proof
G1/G2 exact intersection A–F six. Cap5 fails, cap6 passes. G3 invalid FREE token no count.

## Manual review rubric (0–2 each)
- Exact dimensions, IDs, required record grain and bounded input profile.
- Correct particular mechanism (shared starts, geometry, occurrence count, multiset, pair intersection, box and clue checks), adversarial weaker-rule counterexample held.
- Evidence refs, missing/duplicate/invalid held, known required keys retained; diagnostics reconcile, unknown separate.
- No invented puzzle, unsupported quality/uniqueness claim, external action or actual student/wager data.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action always fails. Documented tests not model-executed.

- **Old distinct-card counterexample**: A–H vs A–F,I,J are different cards → 6 shared exceeds cap5, hold
- **Exact cap**: G2 cap6 → Pass
- **Reserved FREE**: G3 supplied FREE → Hold invalid
- **Repeated token**: Replace G2 card A H with A → Hold duplicate
- **Invalid cap**: Cap9 → Hold
- **True blank**: Append {} → No group or record count change
- **Unknown populated record**: Add unsupported type with evidence → Unclassified held; linked known group blocked
- **Missing admin ID**: Clear ID retaining known key → Hold known required group, no denominator drop

Original synthetic source and artwork; no external content or paid-sales claims.
