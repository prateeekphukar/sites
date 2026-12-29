# Two variety zero remainder cycle audit

**Manual only • Synthetic starter • Inactive**

Find minimal common integer repeat count from fictional ratios.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope planAlias, revision, unit "count", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope planAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records one scope marker; varieties exactly2 distinct aliases roles A/B; a,b1..1000. c1=b1/gcd(a1,b1), c2 similarly; L=lcm(c1,c2), bunch1=L*a1/b1, bunch2=L*a2/b2. Claim all5.

## Independent expected synthetic result and counterexample
6/10 and4/12 yield cycles5,3; L15, bunch9,5. Larger common multiple30 is not minimal.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional count metadata only. No actual flora, stock, procurement, pricing, substitution advice or actions.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
