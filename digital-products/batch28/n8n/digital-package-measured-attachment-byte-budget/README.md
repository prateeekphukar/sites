# Digital package measured attachment byte budget

**Manual only • Synthetic starter • Inactive**

Review independent measured packed byte counts against fictional count, per-attachment and total bounds. No compression, actual platform rules or uploads.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, filesystem action, URL navigation, extraction, packaging, download or upload nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. No inferred timezone, platform names, actual file paths or URLs.

## Configuration
scope releaseAlias/editionAlias/releaseRevision/version/scopeRef/effectiveAt/maxAttachmentCount positive integer ≤10000/maxPerAttachmentBytes/maxTotalBytes nonnegative integer ≤1e9; expectedSlots slotKey/slotRowId/same scope/rawBytes nonnegative whole ≤1e9/requirementRef; measuredRecords slotKey/recordId/same scope/packedBytes measured whole ≤1e9/evidenceRef/observedAt. Delta packed−raw, per-slot headroom=max−packed. Total/count only complete exact unique slot set; all three gates separately. Raw not estimated packed size.

## Independent expected synthetic result and counterexample
A raw15 measured12, delta−3 and slot headroom−2; B raw4 measured6 delta+2 and headroom4. Total18 headroom2, count2 passes, per-slot gate fails, all gates false. Total-only budget check would incorrectly pass.

Review reason, route and reviewRequired. Known demanded synthetic keys retained when administrative evidence missing. Invalid/unclassified records separate from known evidence; no implicit zero or approval. Match is narrow record arithmetic, not actual compatibility, security or compliance assurance.

## Limits
Metadata only; no actual paths/URLs, filesystem scanning, extraction, account/permission access, secrets, real file hashes/content, customer records, platform software/price claims, security/compliance/marketing or licensing advice, network calls or publishing actions. Synthetic name strings and opaque alias IDs only.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
