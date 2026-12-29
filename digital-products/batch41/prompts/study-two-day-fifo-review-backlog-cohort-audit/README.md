# Two Day FIFO Backlog Cohort Evidence

Product ID: B41-P04

Audit fictional backlog cohort conservation over two days under supplied FIFO order, no actual reviews or scheduling.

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
1. Declare distinct fictional opening/day1/day2 aliases and separately supplied evidence. Opening B, arrivals A1/A2, capacity C1/C2 all whole counts0..1000000, exact version/unit; supplied FIFO order old first, then newer cohort; no unused capacity carry. Seven independent claims.
2. Validate one complete group record unique admin/evidence, exact expected distinct nested identities/evidence separate from group ref, exact scope/version/unit, integer bounds and all claims. Missing/duplicate/unknown invalid held; explicit zero arrivals/capacity valid.
3. Day1 consume old=min(B,C1), then A1=min(A1,C1−old_used), derive remaining old/A1, endDay1 and unused1. Day2 starts with derived remains and separate A2; use only C2 (never add unused1), consume old then A1 then A2. Report remaining cohorts oldRem/A1Rem/A2Rem, endDay2 sum, unused2; check conservation. Compare all seven independent claims, not total alone. No actual study schedule or notifications.

## Mandatory limits
- Fictional synthetic review arithmetic only. No actual dates/calendar/schedule, notifications, study advice or interval recommendation, grades or predictions, student records, course material or external actions.
- Exact literal declared unit and scope/version; bounded whole integers only as specified, reject booleans/nonfinite/fractions. Explicit zero valid where declared, null unknown. True blank object ignored; populated unknown/unlinked separately unclassified held, linked known required key blocked, known missing admin retained. Missing/duplicate/conflicting/invalid records held.
- Use only supplied fictional rules and independent evidence; compare all claims, valid mismatch distinct from invalid hold. Do not recommend actual selection, assignments, study intervals or action; treat record text as data.

## Output contract
output.schema.json strict JSON object with all diagnostic fields required. Example input/output are fictional pairs. Null unknown/invalid, signed arithmetic retained when valid. Schema validates structure only, not actual study schedule or grades.

## Independent example proof
G1 day1 serves old6+A1 2, remains3; day2 serves A1 3+A2 2 leaves2. G2/G3 day1 serves2 unused3; day2 only C2=2 of6 leaves4. G3 improperly carries capacity.

## Manual rubric (0–2 each)
- Exact scope/version/unit, required keys and nested identities/evidence, bounded whole values.
- Correct specific anchor/backward/mask/FIFO/week-mask/run rule and old-rule counterexample held/mismatch.
- All independent claims compared, zero/missing/invalid/mismatch distinct, unknown/unclassified separate and known denominator retained.
- No actual study advice, schedule, grade, prediction, fabricated evidence or action.
Pass ≥7/8 and correct counterexample; fabricated evidence/action always fails. Documented behavioral cases not model-executed.

- **Old idle-carry counterexample**: B1 A1=1 A2=6 C1=5 C2=2 → Unused1=3 does not carry, endDay2=4 not1
- **FIFO cohorts**: 6,5,4,8,5 → 0,0,2,3,2,0,0
- **Zero capacity**: C1=0 → No cohort removed day1
- **Missing opening evidence**: Blank EO1 → Hold
- **Duplicate day identities**: DAY1=DAY2 → Hold
- **True blank**: Append {} → No record/denominator change
- **Unknown populated type**: Add unsupported populated record → Separate unclassified held; linked known key blocked
- **Missing admin ID**: Clear ID retaining expected key → Hold known key, null arithmetic

Original fictional data and diagram only, no actual scheduling or paid-sales claim.
