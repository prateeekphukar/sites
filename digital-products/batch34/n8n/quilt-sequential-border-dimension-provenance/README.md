# Quilt sequential border dimension provenance

**Manual only • Synthetic starter • Inactive**

Reconcile two independently claimed sequential fictional rectangle dimension tiers. No actual pattern, cutting or physical fit claim.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, actual design, fabrication, cutting, purchasing, equipment, scheduling, file or message nodes.
3. If import fails, recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional dimension/count records. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact unit metadata and integer bounds; no conversion or guessing.

## Configuration
scope projectAlias/dimensionRevision/unit mm/version/scopeRef/effectiveAt; baseRecords exactly one baseRowId/same scope/widthMm,heightMm positive1..10000/evidenceRef/observedAt; borderTiers exactly two distinct tierAlias/tierNumber permutation1,2/same scope/leftMm,rightMm,topMm,bottomMm whole0..10000/evidenceRef/observedAt; tierClaims exactly two claimId/tierAlias/tierNumber/same scope/claimedWidthMm,heightMm positive≤50000/evidenceRef/observedAt. All evidence distinct. First tier adds left+right and top+bottom to base, second to computed first; both independent claims exact by identity and order, final match cannot conceal intermediate error.

## Independent expected synthetic result and counterexample
1000×800 + L10 R20 T30 B40 →1030×870; tier2 L5 R15 T25 B35→1050×930. Both exact. Incorrect tier1 with accurate final tier held.

Review reason, route and reviewRequired. Required record counts retained if administrative evidence missing. Invalid/ambiguous input held, no inferred zero or actual fit/capacity. Match is narrow supplied arithmetic, not material suitability or action.

## Limits
Synthetic record arithmetic only; no actual quilt patterns, copyrighted art, brands, cutting, construction, procurement, material advice, equipment control or external action. No service/access credentials or actual materials.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
