# Stitch two-project color deficit rounding

**Manual only • Synthetic starter • Inactive**

Compute synthetic color-specific requirements across two explicitly declared project aliases, subtract one shared stock value per color and round separately. No purchasing or pattern advice.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, file/document access, purchasing, scheduling, fabrication or message nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with original fictional arithmetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Exact integer bounds; no inferred units or rounding policy.

## Configuration
scope recordAlias/scopeRevision/version/scopeRef/effectiveAt/projectAliases exactly two distinct; colorRecords exactly two distinct colorAlias/colorRowId/stockEvidenceRef/same scope/stockMm whole0..1e6/capacityMm integer1..1e6/observedAt/requirements exactly two projectAlias from declared list, requiredMm whole0..1e6 and distinct evidenceRef. Sum both requirements per color, subtract stock once (clamp0), ceil deficit/capacity separately, sum. Equal-capacity pooled lower bound diagnostic only, null for mixed capacity. Never infer real stock or purchase.

## Independent expected synthetic result and counterexample
Color A 60+60−100=20, cap100 yields1; Color B 70+30−80=20, cap100 yields1; separately rounded2 vs equal-capacity pooled ceil40/100=1. Pooling or subtracting stock per project is wrong.

Review reason, route and reviewRequired. Known demanded records retain required counts even if administrative evidence missing. Invalid/ambiguous input held, never inferred as zero, valid fit, actual capacity or approval. Match is narrow fictional arithmetic only, not material suitability or recommendation.

## Limits
Pure fictional record arithmetic; no actual protected patterns, images, brands or chart content, no cutting, shopping, assembly, physical feasibility, material selection or actual external actions. No account or service access.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
