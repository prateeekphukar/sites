# Digital workbook blank demo role parity audit

**Manual only • Synthetic starter • Inactive**

Review supplied blank/demo field role labels and opaque structural tokens; no actual workbook contents, formulas, hashes, private data or file opening.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, filesystem action, URL navigation, extraction, packaging, download or upload nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. No inferred timezone, platform names, actual file paths or URLs.

## Configuration
scope releaseAlias/releaseRevision/worksheetAlias/version/scopeRef/effectiveAt; expectedFields fieldKey/fieldRowId/same scope/role INPUT_EMPTY,INPUT_SAMPLE,FIXED,LABEL,FORMULA/structuralToken opaque required for structural roles, null for inputs/requirementRef; blankRecords and demoRecords fieldKey/recordId unique across both/same scope/role/state EMPTY,SAMPLE,FIXED,LABEL,FORMULA/structuralToken exact declared for structural, null input/evidenceRef unique/observedAt. INPUT_EMPTY blank EMPTY, demo EMPTY/SAMPLE; INPUT_SAMPLE blank EMPTY, demo SAMPLE; structural both exact role+token. Distinguish blank sample leak and token mismatch; no actual content comparisons.

## Independent expected synthetic result and counterexample
Both copies have same three populated fields, but A blank sample leak, B formula token mismatch; C/D matched. 2/4 parity pairs, 1 leak, 1 structural mismatch. Correct A blank EMPTY and B token exact passes while valid demo sample difference is accepted.

Review reason, route and reviewRequired. Known demanded synthetic keys retained when administrative evidence missing. Invalid/unclassified records separate from known evidence; no implicit zero or approval. Match is narrow record arithmetic, not actual compatibility, security or compliance assurance.

## Limits
Metadata only; no actual paths/URLs, filesystem scanning, extraction, account/permission access, secrets, real file hashes/content, customer records, platform software/price claims, security/compliance/marketing or licensing advice, network calls or publishing actions. Synthetic name strings and opaque alias IDs only.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
