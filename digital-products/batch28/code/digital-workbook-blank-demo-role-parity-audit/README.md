# Digital Workbook Blank Demo Role Parity Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs digital-workbook-blank-demo-role-parity-audit digital-workbook-blank-demo-role-parity-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Release/version. Expected type expected id/worksheet/field/role; roles INPUT_EMPTY, INPUT_SAMPLE, FIXED, LABEL, FORMULA; optional opaque token for structural role. Blank type blank and demo type demo same scope/key/role, independent unique id/evidence, state EMPTY/SAMPLE/FIXED/LABEL/FORMULA; structural token supplied for FIXED/LABEL/FORMULA.

## Evidence policy
Blank input requires EMPTY; demo sample required only INPUT_SAMPLE. Structural roles must both match exact tokens (including optional declared). Distinguish blank sample leakage. No actual formulas/text, workbook opening or personal data.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional metadata only; no actual files/paths/access, URL dereferencing, extraction, uploads/downloads, software, privacy, licensing, security, compliance or account claims.
