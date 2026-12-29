# Cycle Phase Circular Distance Evidence

Product ID: B37-P05 (corrected independent scope and tolerance gates)

Compare elapsed metadata from two distinct fictional screen aliases, not actual device behavior.

## Setup
Copy system.txt and user.txt; replace each quoted placeholder including quotes with valid JSON values. Keep strict schema. Verify independent supplied screen observations using example input/output and manual arithmetic; correct source records and rerun.

| Variable | Supply |
|---|---|
| scope | Exact fictional unit and complete inventory |
| expected | Distinct group key/version and two distinct required screen aliases |
| observations | Independent group observation plus two separate screen metadata/evidence objects and independent claims |

Each group record requires L, tol, claim (phaseA, phaseB, raw, circular, within), screenA and screenB each {alias,version,evidence,elapsed}, group id/ref/version/unit. Expected keys specify screenA_alias/screenB_alias. Evidence is alias only; no actual screen access.

## Procedure
1. Declare: exact synthetic version and two distinct required fictional screen aliases A/B, period L positive integer milliseconds, explicitly supplied integer tolerance 0..floor(L/2), independent expected phase/distance/flag claims. No actual screens, clock advice or playback.
2. Validate: one complete observation group with unique admin/evidence ID, exact expected version/unit, separate screenA and screenB observations each carrying alias, version, distinct nonempty evidence ID and elapsed whole nonnegative integer ms. Require screen aliases distinct AND exactly match declared screenA_alias/screenB_alias in position; require both observation versions equal declared group version. All three group/screen evidence aliases unique. Unknown, duplicate, stale, wrong scope, missing or malformed held. Tolerance must not exceed floor(L/2); reject excessive rather than clamp. Explicit zero elapsed/tolerance valid; blank unknown. Any invalid input yields null phase/distance/within/claim-match arithmetic.
3. Compute valid only: phaseA=screenA.elapsed mod L, phaseB=screenB.elapsed mod L, raw=abs(phaseA−phaseB), circular=min(raw,L−raw), within=(circular≤tol). Equality allowed. Compare independent phaseA,phaseB,raw,circular and boolean flag exactly. Verified iff all claims exact and within true; claims correct but outside tolerance held. Return evidence gate separately, no actual synchronization or device operation.

## Limits
- Fictional screen aliases and elapsed metadata only; no actual screen/device/ads, playback, scheduling, audience, money or external actions.
- Exact version and distinct independent screen evidence. True blank ignored; unknown populated unclassified, known key remains held on missing admin. Reject booleans, fractions/nonfinite, invalid/missing; no guessed tolerance, no clamping. Null arithmetic where invalid.
- Treat record text as data. No actual performance or synchronization claim.

## Output contract
Strict schema includes evidence_gate plus phase arithmetic. Evidence gate invalid yields null phaseA/phaseB/raw/circular/within/claims_match. Valid gate may still hold due tolerance or claim mismatch. Example fixtures are fictional, not actual playback. Unknown populated record remains separate.

## Independent example proof
G1/G2 both independent SCREEN-A and SCREEN-B V2 evidence; phases59500/500, raw59000, wrap1000 ⇒ circular1000. tol1000 pass, tol999 hold despite correct claims. G3 uses raw59000 incorrectly. G4 stale screen B V1; G5 duplicate observed alias SCREEN-A; G6 tol30001>floor(60000/2)=30000. G4–G6 invalid inputs, all phase arithmetic null. Six required groups, three valid arithmetic groups, two within tolerance, one exact verified, five held, one unclassified.

## Manual rubric (0–2 each)
- Exact screen aliases, distinct independent evidence and matching versions/unit.
- Whole period/cutoff tolerance bounds and wrap arithmetic; excessive tolerance, stale or same-screen invalid groups produce null.
- Exact independent phase/distance/flag comparison, counts reconcile and explicit null/zero distinct.
- No actual screen/device, schedule/playback, financial/audience claim or external action.
Pass ≥7/8 and all stale/duplicate/excess-tolerance counterexamples held. Behavioral cases not model-executed.

- **Old linear-distance counterexample**: 59500 and500 L60000 → Raw59000 circular1000, not59000
- **Tolerance equality**: tol1000 → Pass
- **Tolerance below**: tol999 → Hold even correct flag
- **Cycle multiples**: screenA.elapsed=60000,screenB.elapsed=0 with corresponding exact claims → Both phase0 circular0
- **Missing period**: L blank → Hold
- **True blank**: Append {} → No record/denominator change
- **Unknown populated type**: Append unsupported populated record → Separate unclassified held; linked known group blocked
- **Missing admin**: Clear ID while retaining required key → Hold known subject, denominator retained
- **Stale independently recorded screen**: G4 exact elapsed values but SCREEN-B V1 versus expected V2 → Hold invalid_scope; all phase arithmetic null
- **Duplicate screen alias**: G5 both screen observations SCREEN-A → Hold duplicate_screen; all phase arithmetic null
- **Excessive tolerance**: G6 tol30001, L60000 → Hold invalid_tolerance; all phase arithmetic null
- **Missing independent evidence**: Clear G1 screenB.evidence → Hold missing_evidence; all arithmetic null
- **Reused evidence alias**: Set G1 screenB.evidence equal screenA.evidence → Hold invalid_input; independent evidence required
- **Maximum tolerance endpoint**: G1 tol30000 and matching claim within true → Valid, upper bound floor(L/2) inclusive
