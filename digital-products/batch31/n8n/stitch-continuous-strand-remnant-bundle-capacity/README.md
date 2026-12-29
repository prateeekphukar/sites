# Stitch continuous strand remnant bundle capacity

**Manual only • Synthetic starter • Inactive**

Arithmetic capacity of hypothetical continuous-length segments from three compatible remnant length records. No actual cutting, fiber advice or assembly.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file/document access, purchasing, scheduling, fabrication or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional arithmetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds; no inferred units or rounding policy.

## Configuration
scope bundleAlias/scopeRevision/threadAlias/version/scopeRef/effectiveAt; bundleRecords exactly one bundleRowId/requirementRef/same scope/unit mm/continuousLengthMm positive≤1e6/bundleSize1..6/requestedBundles whole0..1e6/observedAt; remnantRecords exactly three distinct remnantAlias/same scope/unit mm/lengthMm whole0..1e6/evidenceRef/observedAt. Floor each separate length/continuous length, report each leftover remainder. Bundle capacity=floor(sum segments/bundleSize), unused whole segments modulus. Pooled length diagnostic only; no splicing/actual cut inference.

## Independent expected synthetic result and counterexample
40+40+40mm, length60, bundle size2, requested1: individual segments0, leftover40 each, bundle capacity0 held, pooled diagnostic1. Same raw total120+0+0 yields2 segments, capacity1 matched.

Review reason, route and reviewRequired. Known demanded records retain required counts even if administrative evidence missing. Invalid/ambiguous input held, never inferred as zero, valid fit, actual capacity or approval. Match is narrow fictional arithmetic only, not material suitability or recommendation.

## Limits
Pure fictional record arithmetic; no actual protected patterns, images, brands or chart content, no cutting, shopping, assembly, physical feasibility, material selection or actual external actions. No account or service access.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
