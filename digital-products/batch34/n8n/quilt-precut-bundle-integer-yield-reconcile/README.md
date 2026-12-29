# Quilt precut bundle integer yield reconcile

**Manual only • Synthetic starter • Inactive**

Compare fictional three-component count-only bundle capacity using bottleneck integer yield; no actual cutting, pattern or purchase advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual design, fabrication, cutting, purchasing, equipment, scheduling, file or message nodes.
3. If import fails, recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional dimension/count records. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact unit metadata and integer bounds; no conversion or guessing.

## Configuration
scope projectAlias/bundleRevision/unit count/version/scopeRef/effectiveAt; targetRecords one targetRowId/same scope/targetBundles integer0..1e6/evidenceRef/observedAt; stockRecords three distinct componentAlias/same scope/stockCount0..1e6/requiredPerBundle1..1e6/evidenceRef/observedAt; capacityClaims exactly one claimId/same scope/claimedCapacity0..1e6/leftovers array exactly3 distinct componentAlias and claimedLeftover0..1e6/evidenceRef/observedAt. Per-component floor(stock/req); complete bundles=min floors; leftovers stock−capacity×req by component. Exact claims and target met independently. No actual cutting.

## Independent expected synthetic result and counterexample
Stock11,9,17 and requirements2,3,4 gives floors5,3,4; bottleneck3 complete, leftovers5,0,5. Claim capacity4 from another component held. Target4 held even with exact3/leftovers.

Review reason, route and reviewRequired. Required record counts retained if administrative evidence missing. Invalid/ambiguous input held, no inferred zero or actual fit/capacity. Match is narrow supplied arithmetic, not material suitability or action.

## Limits
Synthetic record arithmetic only; no actual quilt patterns, copyrighted art, brands, cutting, construction, procurement, material advice, equipment control or external action. No service/access credentials or actual materials.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
