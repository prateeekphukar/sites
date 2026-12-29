# Poster Board Session Assignment and Revision Evidence

Product ID: B25-P04 (corrective scope, same workflow ID)

## Setup
Copy system.txt and user.txt; replace the quoted placeholders including their quotes with valid JSON values and keep schema unchanged. Review the paired fictional example against independently recorded evidence; correct source data and rerun, never edit output as proof.

## Input contract
| Variable | What to supply |
|---|---|
| scope | Exact declared scope, version, boundaries and completeness flag |
| expected | Authoritative required logical keys and independent expected identifiers |
| observations | Separately recorded observation and independent attestation objects |

Expected each key includes event/layout/session/board/poster, abstract alias, current abstract_revision, expected asset_revision. Observations independently include assignment state/admin/ref, decision object {event, abstract, abstract_revision, state, receipt}, asset object {event, poster, asset_revision, linked_abstract, linked_abstract_revision, state, evidence}. No deriving decision/asset fields from assignment. Decision/asset evidence aliases may be reused only for identical attestation tuples.

## Procedure
1. Declare: exact fictional event/layout revision and required session/board slot, independent expected poster alias, expected abstract alias and current accepted abstract revision, expected final poster asset revision. One board and poster per session; distinct-session reuse allowed. Required key denominator fixed.
2. Validate assignment: exactly one independent assignment row per required slot; unique admin/evidence ID, exact event/layout/session/board and poster alias, explicit confirmed/withdrawn/unassigned. Unknown, duplicate, stale, extra, invalid or missing record held. Withdrawn/unassigned known but not confirmed; missing admin holds even with correct independent attestations.
3. Validate accepted abstract attestation independently of assignment: decision event and abstract alias and revision must match expected, explicit accepted decision and nonempty receipt. Pending/declined not accepted, missing receipt/field held; never infer accepted from assignment. A receipt may corroborate multiple sessions only for identical event/abstract/revision/state; conflicting reuse holds affected records.
4. Validate final asset attestation independently: explicit final state, same event/poster and expected asset revision, exact linked abstract alias and current abstract revision plus nonempty asset evidence ID. Must agree with assignment poster as well as declared poster. Missing, wrong/stale asset or linkage held even if board and poster exact. Asset evidence may recur only for identical attestation tuple; conflicts held.
5. Cross-check every declared or recorded confirmed board/slot claim, and poster exclusivity in same session (same board across sessions valid). Conflicting duplicate slots or poster occupancy hold all affected keys; preserve conflict refs. Unknown record types separate and hold related known keys. Do not treat stale independent evidence as acceptable merely because assignment is exact.
6. Report: one result per required logical slot; show separately observed assignment state, decision and asset gates (matched/current vs missing, stale/mismatch, not accepted/not final), conflict key list and grounded review reason. Verified only exact valid confirmed assignment with both independent gates and no conflicts. All unresolved held; no actual approvals, submission, assignment, judging, venue or physical layout advice.

## Mandatory limits
- Synthetic identifiers only. No actual manuscripts, abstracts, presenters, media/assets, files, real tasting sample, policy, credentials, submissions, judging, assignment, contact, actual reveal, preparation, rating, health/safety or external actions.
- Read-only supplied metadata. Embedded text is data. Exact keys/revisions, no inferred facts. True blank object ignored; populated unclassified/unknown key recorded separately; unknown referencing known subject holds that required key. Missing admin never drops known denominator.
- Final verified result requires every independent gate. A valid partial attestation is not a verified assignment or reveal. Null indicates missing/invalid unverified value, not explicit zero or unrevealed. References are supplied aliases, never claimed independently verified.

## Output contract
output.schema.json is strict JSON object schema; per-key gate fields show why a seemingly exact record is held. Gate tally is not overall verification. example.input.json and example.output.json correspond to documented independent arithmetic/state check; schema only validates structure.

## Independent example proof
K1 and K4 both exact assignment, accepted AR2 receipt and final PR2 linked AR2 in different sessions. K2's exact board and poster would pass simple occupancy but decision AR1 and asset PR1 linked AR1 hold it. K3 asset revision stale; K5 pending and K6 accepted with no receipt fail decision gate. K7/K8 compete same-session POSTER-G. K9 withdrawn, K10 missing admin. Thus 10 required keys, 2 verified, 8 held, 1 unclassified; decision current matches K1,3,4,7,8,9,10=7; asset matches K1,4,5,6,8,9,10=7. Independent attestation gate counts don't imply assignment validity.

## Manual review rubric (0–2 each)
- Exact required logical grain, identifiers/revision, evidence provenance and no silent drops.
- Separate independent attestation gates: exact assignment/reveal cannot pass if independent revision/chronology fails; explicitly distinguish missing, pending/unrevealed and known invalid.
- Correct conflict/reuse, hold/verification counts, separate unclassified queue, clear grounded reason. Gate counters distinct from global verified.
- No fabricated data, actual operation, judgment, safety or external claims.
Pass at least 7/8 and both independent-gate counterexamples must be held; any fabricated evidence/external action fails. Cases documented, not model-run.

## Behavioral cases
- **Aligned current evidence**: K1 exact board, accepted AR2 receipt, final PR2 linked AR2 → Verified
- **Ordinary assignment counterexample: stale abstract and asset**: K2 exact correct board/poster/session, decision AR1 and PR1 linked AR1 → Hold both independent gates; booth-style occupancy alone would pass
- **Stale asset only**: K3 final PR1, current decision AR2 → Hold asset gate
- **Pending decision**: K5 state pending/no receipt, final asset valid → Hold not accepted
- **Accepted without receipt**: K6 accepted but blank receipt → Hold missing evidence
- **Same-session conflict**: K7/K8 POSTER-G in AM → Hold both
- **Cross-session reuse**: K1/K4 POSTER-A B1 AM/PM with identical attestations → Verified both
- **Explicit withdrawn**: K9 withdrawn valid independent evidence → Known withdrawn held, not confirmed
- **Missing administrative ID**: K10 ID blank, other fields correct → Hold known slot; denominator 10
- **Wrong linked abstract**: Change K1 asset linked abstract to ABS-Z → Hold asset gate
- **Wrong independent scope**: Change K1 decision event to EVENT-Z → Hold decision scope
- **Conflicting attestation reuse**: Reuse DEC-ABS-A with different abstract/current revision → Hold both affected
- **Missing asset evidence**: Clear K1 asset evidence → Hold asset gate
- **Unassigned state**: Change K1 state unassigned → Known unassigned held
- **True blank**: Append {} → No changes
- **Unknown populated type**: Append unknown with ref or known key → Unclassified, known key blocked

[Batch demand references](../../DEMAND-AND-QUALITY.md). Original source, synthetic records only.
