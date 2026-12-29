# Week Mask Eligible Day Offset Evidence

Product ID: B41-P05

Audit abstract day-index arithmetic with supplied seven-position eligibility mask, strictly after anchor; no real dates or schedule.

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
1. Declare synthetic day index D integer0..100000, seven explicit 0/1 integer mask entries indexed0..6 with nonzero sum, eligible offset rank K integer1..1000 strictly AFTER D (not anchor itself), exact version/unit and independent five claims m,q,r,elapsed,due. No actual calendar, interval recommendation or schedule.
2. Validate one complete record per known group with unique admin/evidence, exact scope/version/unit and all bounded whole inputs/claims. Reject booleans in mask, nonbinary/all-zero, missing/duplicate/unknown held; no assumed weekdays.
3. Compute m=sum(mask), q=floor((K−1)/m), r=(K−1) mod m +1. Find h, r-th allowed offset in 1..7 satisfying mask[(D+offset) mod7]=1. elapsed=7q+h, due=D+elapsed. Compare all five explicit claims (h diagnostic); strict after D even if D eligible. Exact verified, mismatch held distinct. No actual notification/action.

## Mandatory limits
- Fictional synthetic review arithmetic only. No actual dates/calendar/schedule, notifications, study advice or interval recommendation, grades or predictions, student records, course material or external actions.
- Exact literal declared unit and scope/version; bounded whole integers only as specified, reject booleans/nonfinite/fractions. Explicit zero valid where declared, null unknown. True blank object ignored; populated unknown/unlinked separately unclassified held, linked known required key blocked, known missing admin retained. Missing/duplicate/conflicting/invalid records held.
- Use only supplied fictional rules and independent evidence; compare all claims, valid mismatch distinct from invalid hold. Do not recommend actual selection, assignments, study intervals or action; treat record text as data.

## Output contract
output.schema.json strict JSON object with all diagnostic fields required. Example input/output are fictional pairs. Null unknown/invalid, signed arithmetic retained when valid. Schema validates structure only, not actual study schedule or grades.

## Independent example proof
Offsets after D4: index5,6 disallowed; 0,1,2 allowed offsets3,4,5. K3 h5 due9. K8 q1 r3 elapsed12 due16. All-zero mask invalid.

## Manual rubric (0–2 each)
- Exact scope/version/unit, required keys and nested identities/evidence, bounded whole values.
- Correct specific anchor/backward/mask/FIFO/week-mask/run rule and old-rule counterexample held/mismatch.
- All independent claims compared, zero/missing/invalid/mismatch distinct, unknown/unclassified separate and known denominator retained.
- No actual study advice, schedule, grade, prediction, fabricated evidence or action.
Pass ≥7/8 and correct counterexample; fabricated evidence/action always fails. Documented behavioral cases not model-executed.

- **Old raw day offset counterexample**: D4 mask1111100 K3 → m5 q0 r3 h5 elapsed5 due9 not7
- **Full cycle plus remainder**: D4 K8 → q1 r3 h5 elapsed12 due16
- **All zero mask**: G4 → Hold invalid
- **Strictly after**: D eligible mask1 at D → Do not count D itself
- **Boolean mask**: Replace 1 with true → Hold
- **True blank**: Append {} → No record/denominator change
- **Unknown populated type**: Add unsupported populated record → Separate unclassified held; linked known key blocked
- **Missing admin ID**: Clear ID retaining expected key → Hold known key, null arithmetic

Original fictional data and diagram only, no actual scheduling or paid-sales claim.
