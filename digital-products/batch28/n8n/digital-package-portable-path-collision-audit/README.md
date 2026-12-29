# Digital package portable path collision audit

**Manual only • Synthetic starter • Inactive**

Audit synthetic relative name strings against a conservative portable naming profile and canonical full-path/prefix conflicts. Never open or create an actual path.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, filesystem action, URL navigation, extraction, packaging, download or upload nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. No inferred timezone, platform names, actual file paths or URLs.

## Configuration
scope releaseAlias/releaseRevision/version/scopeRef/effectiveAt/inventoryComplete boolean/requiredFileCount 1..10000; fileRecords fileRecordId/relativePath/same scope/evidenceRef/observedAt. Fictional strings only, 1–4 slash components, ≤80 ASCII chars/component and ≤320 chars overall; allowed A–Z,a–z,0–9,underscore,hyphen,dot; leading/trailing dot prohibited; reserved DOS base CON PRN AUX NUL COM1..9 LPT1..9 case-insensitive regardless extension. Canonical ASCII lowercase, whole-component prefix conflicts only. Not OS compliance or actual file validation. Invalid record/path held; count distinct valid canonical destinations.

## Independent expected synthetic result and counterexample
Docs/Guide.pdf and docs/guide.pdf canonical collide; README vs README/Guide.pdf file/directory prefix conflict; AUX.txt unsupported; Start-Here.txt clear. Six raw, four distinct canonical destinations, one clear and five held. Original string equality alone would miss both conflict mechanisms.

Review reason, route and reviewRequired. Known demanded synthetic keys retained when administrative evidence missing. Invalid/unclassified records separate from known evidence; no implicit zero or approval. Match is narrow record arithmetic, not actual compatibility, security or compliance assurance.

## Limits
Metadata only; no actual paths/URLs, filesystem scanning, extraction, account/permission access, secrets, real file hashes/content, customer records, platform software/price claims, security/compliance/marketing or licensing advice, network calls or publishing actions. Synthetic name strings and opaque alias IDs only.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
