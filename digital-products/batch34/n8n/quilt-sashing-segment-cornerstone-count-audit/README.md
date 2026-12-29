# Quilt sashing segment cornerstone count audit

**Manual only • Synthetic starter • Inactive**

Compare fictional count records for interior horizontal/vertical segments and cornerstones. Arithmetic only; no actual pattern or construction advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual design, fabrication, cutting, purchasing, equipment, scheduling, file or message nodes.
3. If import fails, recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional dimension/count records. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact unit metadata and integer bounds; no conversion or guessing.

## Configuration
scope projectAlias/gridRevision/unit count/version/scopeRef/effectiveAt; gridRecords exactly one gridRowId/same scope/rows,columns whole1..100/evidenceRef/observedAt; countClaims exactly one claimId/same scope/claimedHorizontal/claimedVertical/claimedCornerstones whole0..10000/independent evidenceRef/observedAt. Interior horizontal (R−1)×C, vertical R×(C−1), cornerstones (R−1)(C−1). Singleton explicit zeros; no perimeter count inferred.

## Independent expected synthetic result and counterexample
3×4 yields horizontal8, vertical9, corners6. Swapping horizontal/vertical preserves the sum17 but holds. 1×1 yields all explicit0.

Review reason, route and reviewRequired. Required record counts retained if administrative evidence missing. Invalid/ambiguous input held, no inferred zero or actual fit/capacity. Match is narrow supplied arithmetic, not material suitability or action.

## Limits
Synthetic record arithmetic only; no actual quilt patterns, copyrighted art, brands, cutting, construction, procurement, material advice, equipment control or external action. No service/access credentials or actual materials.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
