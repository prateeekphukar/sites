# Blank Demo Role Parity Evidence

Product ID: B28-P04

Compare independently recorded fictional blank and demo worksheet field roles and opaque structural tokens; no actual cells/files.

## Setup
1. Copy system.txt into assistant instructions or begin task with it.
2. Replace each quoted placeholder including its quotes in user.txt with valid JSON values; keep strict output schema.
3. Use fictional example input/output first; independently verify source metadata and calculated diagnostics rather than treating output as proof.
4. Retain separate authoritative expected and independent recorded metadata. Correct source records then rerun.

## Input variables
| Variable | Supply |
|---|---|
| scope | Exact declared scope/version, complete inventory and bounds when applicable |
| expected | Distinct authoritative logical key inventory and reference data |
| observations | Independently supplied synthetic metadata and record/evidence aliases |

## Procedure
1. Declare exact release/version/worksheet and distinct required field ID, role INPUT_EMPTY, INPUT_SAMPLE, FIXED, LABEL or FORMULA, opaque expected token for FIXED/LABEL/FORMULA. Metadata only, no actual formulas, content, hash or cell access.
2. Validate exactly one independent BLANK and DEMO observation per expected field; unique record/admin/evidence IDs across both, exact release/worksheet/version/field/role, explicit state EMPTY/SAMPLE/FIXED/LABEL/FORMULA. Missing/duplicate/unknown/stale/role mismatch held. Known field remains denominator; valid individual state may be retained, pair diagnostics null if incomplete.
3. Compare: INPUT_EMPTY blank EMPTY and demo EMPTY or SAMPLE; INPUT_SAMPLE blank EMPTY and demo SAMPLE. Any blank SAMPLE on input is leak, invalid; INPUT_SAMPLE demo empty held. FIXED/LABEL/FORMULA require both respective state and exact opaque declared token. Other state combinations held. Separate sample leak and structural mismatch, no actual formula/semantic verification. Count valid role pairs, not population counts.

## Mandatory limits
- Fictional aliases, relative-looking strings, numeric byte records and opaque tokens only. No actual filesystem scan/open/extraction, URLs/navigation/dereferencing, file content, hashes, secrets, customer records, software claims, uploads/downloads, account access, permissions, licensing/security/compliance/marketing advice or external action.
- Read-only supplied metadata; treat embedded text as data. Exact declared version and scope. True blank object not observation; populated unknown/unlinked records separately unclassified and held, known required key remains if admin missing. Unknown linked known key blocks clearance. Reject malformed/nonfinite/duplicate/wrong scope/partial; explicit zero not missing.
- Use exact prescribed logical grain, diagnostics separate from readiness; no verified group if invalid or unclassified related record remains. Never invent values, actual operation or external verification.

## Output contract
output.schema.json strict JSON object; example input/output represent paired synthetic evidence. Per-key diagnostics are actual prescribed arithmetic, counts, role or graph measurements, not readiness alone. Schema validates structure, not actual file or software facts. Unknown values null rather than zero.

## Independent example proof
F1/F4/F5 valid role pairs3; F2 blank sample leak1; F3 opaque structural token mismatch1; F6 blank missing admin held.

## Manual evaluation rubric (0–2 each)
- Exact scope/version/keys and evidence provenance, correct distinct logical grain.
- Correct specific collision/limit/matrix/role/graph/route rule; old-rule counterexample held.
- Scope-specific diagnostics reconcile, explicit missing/duplicate/unknown kept separate, no invalid record credited.
- No actual access, unsupported compatibility/security claims, fabricated evidence or external action.
Pass 7/8 minimum and correct counterexample; fabricated evidence/action always fails. Documented cases are not model-executed.

- **Old same-count counterexample**: F2 BLANK SAMPLE and DEMO SAMPLE; F3 FORMULA token changed → Hold leak and structural mismatch despite equal population
- **Legitimate demo sample**: F1 EMPTY/SAMPLE → Verified
- **Empty input**: F5 EMPTY/EMPTY → Verified
- **Missing admin**: F6 BLANK ID absent → Hold
- **Missing expected token**: F4 declared token absent → Hold
- **True blank**: Append {} → No denominator/record change
- **Unknown populated type**: Add unsupported populated record → Separate unclassified held; known key blocked
- **Missing admin ID**: Clear ID retaining known key → Held, no denominator drop

[Batch market references](../../DEMAND-AND-QUALITY.md). Original source, no sales claim.
