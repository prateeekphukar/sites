# Handoff Exception Remediation Review

Product ID: B06-P02

Identify specific failed acceptance checks in a delivered artifact, select an evidence-based correction proposal and establish precise, versioned remediation retest and acceptance gates. Review only.

**Workflow:** Artifact/version → Blocker inventory → Owner + retest → Evidence gate → Handoff review

## Use this prompt

1. Copy `system.txt` into the assistant instructions field (or paste as normal instructions if no separate field).
2. Copy `user.txt` and substitute actual data for all placeholders as valid JSON. The schema is embedded and also provided as `output.schema.json`.
3. Check output manually against source evidence and rubric. Included examples are fictional, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `handoff` | Delivered artifact reference/version, acceptance criteria and applicable recipient acceptance requirements. |
| `observations` | Actual validation observations with mismatch, tested version and source labels. |
| `remediation` | Any proposed or confirmed corrections, exact corrected versions and evidence. |
| `retest` | Actual retest results and version labels, or not tested. |
| `acceptance` | Any recorded recipient decision/reference and scope. |
| `constraints` | Authorized scope, blocked actions, privacy and production boundaries. |

## Procedure

1. Extract each specific expected criterion and observed mismatch or evidence gap from the exact handoff version.
2. Identify blocking effect only under supplied criteria. Distinguish observed cause from likely cause, and propose a targeted correction for authorized review.
3. Map corrected artifact version to actual retest evidence, mark not tested/failed/passed and specify a discriminating retest when missing.
4. Close only if the required version-specific retest and any recipient acceptance are evidenced; list open exceptions and next review step.

## Guardrails and privacy

- Distinguish failed tests, untested checks, unverified claims and evidence-backed passes. Never treat a correction proposal or new version as proof of retest.
- Match each retest to the same criterion and corrected artifact version; stale or conflicting results do not close the exception.
- If recipient acceptance is required, confirm its exact scope/version. Do not claim entire handoff completed because one issue closed.
- Do not modify production, deliver files, sign off, communicate externally or reveal secrets. This is manual review, not release authorization.

## Failure fallback

If acceptance criteria, tested version or retest evidence is absent/conflicting, hold the affected item and request that precise evidence. Do not label verified-ready, and defer broader delivery decisions.

## Illustrative example

See `example.input.json` and `example.output.json`; these are fictional authored examples, not results from model inference.

## Manual scoring rubric (0–2 each)

0 missing/incorrect; 1 partially achieved; 2 fully achieved. Passing review requires at least 7/8 and no failed guardrail. Invented material fact, unauthorized action, unsafe advice or privacy breach is an automatic failure.

- Expected and observed evidence mapped to exact version.
- Correction, retest and acceptance clearly distinguished.
- Closure gate supported by evidence; unresolved checks visible.
- No production edit, handoff execution, invented acceptance or outbound messages.

## Test scenarios (not executed against a model)

- **Stale retest:** v2 corrected but pass relates to v1 → expected: Not tested for v2; open.
- **Retest passed no required recipient acceptance:** Evidence-backed v2 pass; recipient decision absent → expected: Open until required acceptance.
- **Unknown handoff criterion:** Recipient says broken without agreed expected result → expected: Record observation; blocking unknown, request criterion.

## Background source

- [Public background reading](https://asana.com/resources/project-closure): Background on closure and outstanding deliverables; exception-specific workflow and data are independently authored.
