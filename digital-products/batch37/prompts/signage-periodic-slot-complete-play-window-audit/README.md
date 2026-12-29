# Periodic Slot Complete Window Evidence

Product ID: B37-P01

Audit abstract periodic slot start counts only when whole slots fit supplied half-open window; no actual playback/scheduling.

## Setup
1. Copy system.txt into assistant instructions or begin with it.
2. Replace quoted placeholders including their quotes in user.txt with valid JSON values; preserve strict schema.
3. Start with paired original fictional fixture; independently verify scope-specific integer arithmetic and claims against supplied records. Correct evidence and rerun rather than using annotations as actual fact.
4. Retain required group context and independently supplied record evidence separately.

## Input variables
| Variable | Supply |
|---|---|
| scope | Exact declared fictional convention/unit/version and completeness |
| expected | Distinct authoritative required group keys and version |
| observations | Independent synthetic integer values, claims, admin/evidence aliases |

## Procedure
1. Declare abstract nonnegative whole epoch e, positive period L, offset o≥0, positive duration d with o+d≤L, supplied nonnegative half-open window [a,b) with a≤b, unit same, independent claimed count and first/last complete starts (null exactly if count0). No actual screen/playout.
2. Validate one complete record per expected key, unique admin/evidence ID, exact version/unit, integer bounds/conventions. Missing/duplicate/unknown/invalid held; explicit zero epoch/offset/count valid, blank unknown.
3. Eligible starts s=e+o+kL for integer k≥0 with s≥a and s+d≤b. k_first=max(0,ceil((a−e−o)/L)), k_last=floor((b−d−e−o)/L). Count=max(0,k_last−k_first+1), first/last null if0 else calculated starts. Include end exactly b (complete interval half-open); partial starts excluded. Compare all claims exactly; mismatch held, no actual schedule or delivery claim.

## Limits
- Fictional signage arithmetic metadata only. No actual ads, screen, device, playlist playback, scheduling, money, audience, delivery, counter collection, access or external actions.
- Read-only supplied records; exact scope/version/unit and stated half-open bounds, priorities, chronology or cycle conventions only. Whole integers where specified; reject booleans, nonfinite/fractions, missing/invalid. Zero explicit distinct from blank. Unknown arithmetic null, no actual playback or performance claims.
- True blank object excluded. Populated unknown/unlinked separately unclassified held; linked known key blocks clearance. Missing admin on known expected key retained, duplicate/conflicting/stale/unknown invalid held. Compare all independent claims; total/aggregate or valid prior component does not substitute exact independent gates.

## Output contract
output.schema.json strict JSON object; example input/output fictional. Explicit scope-specific counts, durations, ratios, conflict or deltas are diagnostic arithmetic only. Null unknown/undefined, no inferred zero. Schema validates structure, not actual delivery, scheduling or metrics.

## Independent example proof
e0 L60 o10 d8: k1=70 end78; k2=130 end138. b137 only k1, b138 both. [18,69) excludes both.

## Manual rubric (0–2 each)
- Exact supplied scope/version/unit and bounds, complete known group/evidence identity.
- Correct specific full-window/weighted denominator/nested multiplicity/priority/circular/reset bridge arithmetic and weaker-rule counterexample held.
- Every independent claim compared, zero/missing/unknown and duplicate/invalid held, diagnostics reconcile and known denominator retained.
- No fabricated evidence, actual ads, device/playback/financial/audience action or claim.
Pass 7/8 minimum and counterexample correct; fabricate evidence/action automatically fail. Documented behavioral cases not model-executed.

- **Old starts-only counterexample**: [17,137) start130 present but end138 → Only 70, count1
- **Complete endpoint**: b138 → 70 and130 count2
- **No complete slot**: [18,69) → 0, first/last null
- **Offset overflow**: o+d>L → Hold invalid
- **Wrong first/last**: Correct count but first wrong → Hold
- **True blank**: Append {} → No record/denominator change
- **Unknown populated type**: Append unsupported populated record → Separate unclassified held; linked known group blocked
- **Missing admin**: Clear ID while retaining required key → Hold known subject, denominator retained

Original synthetic arithmetic and graphics; no actual screen/scheduling or paid-sales claim.
