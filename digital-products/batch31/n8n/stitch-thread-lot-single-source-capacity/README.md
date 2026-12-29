# Stitch thread lot single source capacity

**Manual only • Synthetic starter • Inactive**

Check synthetic length capacity under explicitly supplied single-source requirement, keeping combined diagnostic and candidate aliases separate. No actual lot/material selection or purchase.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file/document access, purchasing, scheduling, fabrication or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional arithmetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds; no inferred units or rounding policy.

## Configuration
scope threadAlias/colorAlias/scopeRevision/version/scopeRef/effectiveAt; requirementRecords one requirementRowId/requirementRef/same scope/unit mm/needMm positive≤1e6/singleLotRequired YES or NO/observedAt; lotRecords exactly two distinct lotAlias/same scope/unit mm/availableMm0..1e6/evidenceRef/observedAt. Combined=sum, maxSingle=max, candidate list aliases with available≥need (no chosen lot). YES requires at least one eligible single lot; NO combined gate. Combined diagnostic never overrides explicit YES.

## Independent expected synthetic result and counterexample
60+40 need80, combined100 meets, max single60 and candidate count0, YES held. NO passes; changing LOT-A to80 yields candidate LOT-A and YES passes without selecting it.

Review reason, route and reviewRequired. Known demanded records retain required counts even if administrative evidence missing. Invalid/ambiguous input held, never inferred as zero, valid fit, actual capacity or approval. Match is narrow fictional arithmetic only, not material suitability or recommendation.

## Limits
Pure fictional record arithmetic; no actual protected patterns, images, brands or chart content, no cutting, shopping, assembly, physical feasibility, material selection or actual external actions. No account or service access.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
