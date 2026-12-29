# Nested playlist multiplicity duration audit

**Manual only • Synthetic starter • Inactive**

One root entry plus two distinct child entries with explicit expansion multiplicity.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope scheduleAlias, revision, unit "s", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope scheduleAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records childRepeat positive≤1000; entries exactly3 distinct entryAlias, one root and two child, duration positive≤100000, count positive≤1000. Child duration=sum duration×count, child count=sum count; root adds child totals×repeat. Claims both stages duration/count.

## Independent expected synthetic result and counterexample
Child 5×3+7=22 s, count4. Root10×2+22×2=64 s, count10. Deduplicated child once gives42/6, wrong.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional signage metadata only. No actual advertisements, devices, scheduling, audience monitoring, financial claims, playback evidence, or external action.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
