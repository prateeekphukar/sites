# Planned Versus Actual Anchor Drift Evidence

Product ID: B41-P01

Compare independently supplied synthetic planned and actual review anchor arithmetic; no actual schedule or study advice.

## Setup
1. Copy system.txt into assistant instructions or begin task with it.
2. Replace quoted placeholders including quotes in user.txt with valid JSON values; preserve strict schema.
3. Use paired fictional example and independently check exact inputs/calculated diagnostics and every claim. Correct supplied evidence and rerun, rather than accepting annotation as fact.
4. Keep authoritative expected groups and independent observations separately.

## Input variables
| Variable | Supply |
|---|---|
| scope | Exact fictional unit/version, bounded convention and completeness |
| expected | Distinct authoritative group keys and required nested aliases/positions |
| observations | Independent synthetic record values, claims and unique admin/evidence IDs |

## Procedure
1. Declare fictional planned and actual distinct identities for required group, separate evidence, exact version/unit day_index. D0 and C whole0..100000, C>=D0; supplied intervals i1/i2 integer1..365, independent four signed arithmetic claims. No interval recommendation or actual schedule.
2. Validate one complete record unique group admin/ref, exact expected distinct plan and actual aliases and evidence (separate from group ref), exact version/unit, bounded integers, all claims. Missing/duplicate/unknown invalid held with null arithmetic, explicit zero day valid.
3. Compute F=D0+i1, N=F+i2 (fixed planned anchor), R=C+i2 (actual-anchor value), drift=R−N signed; compare all 4 claims. Early negative drift valid. Do not use fixed planned N in place of R; only synthetic arithmetic no scheduling/advice.

## Mandatory limits
- Fictional synthetic review arithmetic only. No actual dates/calendar/schedule, notifications, study advice or interval recommendation, grades or predictions, student records, course material or external actions.
- Exact literal declared unit and scope/version; bounded whole integers only as specified, reject booleans/nonfinite/fractions. Explicit zero valid where declared, null unknown. True blank object ignored; populated unknown/unlinked separately unclassified held, linked known required key blocked, known missing admin retained. Missing/duplicate/conflicting/invalid records held.
- Use only supplied fictional rules and independent evidence; compare all claims, valid mismatch distinct from invalid hold. Do not recommend actual selection, assignments, study intervals or action; treat record text as data.

## Output contract
output.schema.json strict JSON object with all diagnostic fields required. Example input/output are fictional pairs. Null unknown/invalid, signed arithmetic retained when valid. Schema validates structure only, not actual study schedule or grades.

## Independent example proof
F10+3=13, N13+7=20; C15+7=22 drift2; C12+7=19 drift−1. G3 fixed anchor wrongly reused.

## Manual rubric (0–2 each)
- Exact scope/version/unit, required keys and nested identities/evidence, bounded whole values.
- Correct specific anchor/backward/mask/FIFO/week-mask/run rule and old-rule counterexample held/mismatch.
- All independent claims compared, zero/missing/invalid/mismatch distinct, unknown/unclassified separate and known denominator retained.
- No actual study advice, schedule, grade, prediction, fabricated evidence or action.
Pass ≥7/8 and correct counterexample; fabricated evidence/action always fails. Documented behavioral cases not model-executed.

- **Old fixed-anchor counterexample**: G3 C15,i2=7 claims R20/drift0 → Expected22/+2 mismatch
- **Positive drift**: 10,3,7,15→13,20,22,2 → Verified
- **Early actual anchor**: C12 → R19 drift−1 valid
- **Actual before D0**: C9 → Hold
- **Duplicate evidence**: EP1=EA1 → Hold
- **True blank**: Append {} → No record/denominator change
- **Unknown populated type**: Add unsupported populated record → Separate unclassified held; linked known key blocked
- **Missing admin ID**: Clear ID retaining expected key → Hold known key, null arithmetic

Original fictional data and diagram only, no actual scheduling or paid-sales claim.
