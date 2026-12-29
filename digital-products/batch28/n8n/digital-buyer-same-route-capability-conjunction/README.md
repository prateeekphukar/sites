# Digital buyer same-route capability conjunction

**Manual only • Synthetic starter • Inactive**

Review independent synthetic capability evidence per declared alternative route. No real software/account, compatibility, free-price or licensing assertions.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, filesystem action, URL navigation, extraction, packaging, download or upload nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. No inferred timezone, platform names, actual file paths or URLs.

## Configuration
scope releaseAlias/releaseRevision/scenarioAlias/version/scopeRef/effectiveAt/requiredCapabilities unique alias set 1..50/expectedRoutes unique complete alternative alias set 1..50; capabilityRecords routeAlias/capabilityAlias/same scope/state SUPPORTED,UNSUPPORTED,UNKNOWN/recordId/evidenceRef/observedAt. Exact required route×capability pair; missing/duplicate/stale/invalid held, unsupported distinct from unknown. Only a route with every valid supported requirement is eligible. Union diagnostic across routes, never combine them to assert eligibility. Any eligible result remains narrow supplied metadata; unclassified flags review.

## Independent expected synthetic result and counterexample
Route A supports OPEN/FREE but not EDIT; B OPEN/EDIT but not FREE. Each supported2/3, unsupported1, union covers3 but fully eligible0. If B FREE changes to independently evidenced SUPPORTED, B eligible1.

Review reason, route and reviewRequired. Known demanded synthetic keys retained when administrative evidence missing. Invalid/unclassified records separate from known evidence; no implicit zero or approval. Match is narrow record arithmetic, not actual compatibility, security or compliance assurance.

## Limits
Metadata only; no actual paths/URLs, filesystem scanning, extraction, account/permission access, secrets, real file hashes/content, customer records, platform software/price claims, security/compliance/marketing or licensing advice, network calls or publishing actions. Synthetic name strings and opaque alias IDs only.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
