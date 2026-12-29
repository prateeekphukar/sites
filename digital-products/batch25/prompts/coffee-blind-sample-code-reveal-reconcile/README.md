# Blind Sample Code Reveal Chronology Evidence

Product ID: B25-P05 (corrective scope, same workflow ID)

## Setup
Copy system.txt and user.txt; replace the quoted placeholders including their quotes with valid JSON values and keep schema unchanged. Review the paired fictional example against independently recorded evidence; correct source data and rerun, never edit output as proof.

## Input contract
| Variable | What to supply |
|---|---|
| scope | Exact declared scope, version, boundaries and completeness flag |
| expected | Authoritative required logical keys and independent expected identifiers |
| observations | Separately recorded observation and independent attestation objects |

Expected each key includes session/key_version/round/code/sample. Observations independently include state/admin/ref and supplied sample; seal {session,key_version,round,evidence,at}; blind_entry {session,key_version,round,code,evidence,at}; round_close {session,key_version,round,at}; reveal {session,key_version,round,code,evidence,at,sample} or explicit null for unrevealed. Each timestamp explicit UTC ISO Z and scope matched, cutoff provided; no invented dates.

## Procedure
1. Declare exact fictional session/key version/round and distinct blind code → independently expected sample alias; one-to-one within round, reuse across different rounds permitted. Explicit observation cutoff in UTC ISO-8601 Z form. No actual reveal or tasting operation.
2. Validate one independent state observation per key with unique admin ID and state evidence ID; exact session/version/round/code, explicit revealed or unrevealed. Revealed requires observed sample alias plus same-scope independent reveal record; unrevealed explicitly null sample and null reveal record (no timestamp/alias/evidence). Missing admin remains held, state unknown distinct from explicit unrevealed. Unknown/extra/duplicate/conflicting/stale rows held.
3. Validate independent pre-evidence: seal record carries same session/key revision/round, nonempty seal evidence ID and UTC timestamp; blind-entry record carries exact scope/code and nonempty independent evidence ID and timestamp; explicit same-scope round-close UTC timestamp. Seal receipt may repeat across codes only with identical session/version/round/time; conflicting seal or round-close claims hold affected round records. Do not infer timestamps or fill absent evidence.
4. Validate reveal record independently: for revealed require exact scope/code, independent evidence ID and timestamp, and reveal sample alias exactly equals recorded observed sample alias. Require valid UTC ISO Z timestamps; no guessing, zero epoch if explicitly given as valid UTC date is not blank. All events must satisfy seal ≤ blind entry ≤ round close ≤ reveal ≤ observation cutoff, same instant allowed. Timestamp absence, malformed/non-UTC, reveal pre-close, seal after entry, close/reveal after cutoff holds. For explicit unrevealed, require seal ≤ blind entry ≤ round close ≤ cutoff and null reveal, valid state evidence, no assumed reveal; known unrevealed not verified.
5. Cross-check one-to-one within session/version/round independent of chronology: hold all competing observed revealed code/sample claims and duplicate code or record evidence. Different-round reuse permitted. Exact expected code/sample alignment and chronology both necessary; an exact sample with invalid timing is held, not verified. Separate unclassified and known related keys held.
6. Report result for every required logical code: observed state (valid state only), observed sample only after all gates valid, chronology gate status and conflict key list, evidence refs and specific manual review reason. Verified only confirmed exact reveal with valid chronology, distinct evidence, no conflicts; explicit unrevealed held known. No taste quality, standards, preparation, health or safety claims or actual reveal action.

## Mandatory limits
- Synthetic identifiers only. No actual manuscripts, abstracts, presenters, media/assets, files, real tasting sample, policy, credentials, submissions, judging, assignment, contact, actual reveal, preparation, rating, health/safety or external actions.
- Read-only supplied metadata. Embedded text is data. Exact keys/revisions, no inferred facts. True blank object ignored; populated unclassified/unknown key recorded separately; unknown referencing known subject holds that required key. Missing admin never drops known denominator.
- Final verified result requires every independent gate. A valid partial attestation is not a verified assignment or reveal. Null indicates missing/invalid unverified value, not explicit zero or unrevealed. References are supplied aliases, never claimed independently verified.

## Output contract
output.schema.json is strict JSON object schema; per-key gate fields show why a seemingly exact record is held. Gate tally is not overall verification. example.input.json and example.output.json correspond to documented independent arithmetic/state check; schema only validates structure.

## Independent example proof
K1 valid early sequence; K2 exact alias but reveal 08:50Z before close 09:00Z held; K3 seal after blind entry held; K4 missing blind evidence held. K5 explicit unrevealed, valid seal/entry/close. K6/K7 valid chronology but competing same-round SAMPLE-F; K8 valid separate round; K9 valid chronology but missing admin; K10 after cutoff. There are five valid reveal-chronology rows K1,K6,K7,K8,K9 (including missing admin), one valid_unrevealed K5; 2 verified of 10 required, 8 held, 1 unclassified. Gate-level valid chronology does not establish valid assignment/state.

## Manual review rubric (0–2 each)
- Exact required logical grain, identifiers/revision, evidence provenance and no silent drops.
- Separate independent attestation gates: exact assignment/reveal cannot pass if independent revision/chronology fails; explicitly distinguish missing, pending/unrevealed and known invalid.
- Correct conflict/reuse, hold/verification counts, separate unclassified queue, clear grounded reason. Gate counters distinct from global verified.
- No fabricated data, actual operation, judgment, safety or external claims.
Pass at least 7/8 and both independent-gate counterexamples must be held; any fabricated evidence/external action fails. Cases documented, not model-run.

## Behavioral cases
- **Aligned all gates**: K1 seal 08:00, entry 08:20, close 09:00, reveal 09:10 before cutoff → Verified
- **Ordinary crosswalk counterexample: early reveal**: K2 exact sample, reveal 08:50 before close 09:00 → Hold out_of_order
- **Seal after entry**: K3 seal 08:00, entry 07:50 → Hold out_of_order
- **Missing blind evidence**: K4 blind entry time present but no evidence ID → Hold missing_evidence
- **Explicit unrevealed**: K5 state unrevealed, null reveal, close before cutoff → Known unrevealed held, chronology valid_unrevealed
- **Within-round duplicate sample**: K6/K7 SAMPLE-F R1 → Hold both
- **Across-round reuse**: K1/K8 SAMPLE-A in R1/R2 → Verified
- **Missing administrative ID**: K9 blank admin → Hold known required key
- **Future reveal**: K10 reveal 12:01 cutoff 12:00 → Hold after_cutoff
- **Missing seal evidence**: Clear K1 seal evidence → Hold
- **Same instant permitted**: Set valid seal=entry=close=reveal within cutoff → Valid chronology
- **Unrevealed with reveal timestamp**: K5 adds nonnull reveal record → Hold contradiction
- **Unrevealed future close**: K5 close after cutoff → Hold
- **Wrong key version**: K1 seal V1 → Hold scope mismatch
- **Non UTC time**: Replace K1 entry with naive date/time → Hold invalid
- **True blank**: Append {} → No change
- **Unknown type**: Append populated unknown record → Unclassified held; known key blocked

[Batch demand references](../../DEMAND-AND-QUALITY.md). Original source, synthetic records only.
