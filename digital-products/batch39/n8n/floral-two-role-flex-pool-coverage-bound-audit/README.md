# Two role flex pool coverage bound audit

**Manual only • Synthetic starter • Inactive**

Bound aggregate coverage of two separate fictional roles plus one shared pool.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope planAlias, revision, unit "count", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope planAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records one scope marker; roles exactly2 distinct roleAlias, roles A/B, demand/dedicated0..1000000; pools exactly1 distinct poolAlias and available0..1000000. a=max(0,dA−xA), b=max(0,dB−xB), U=max(0,a+b−S), V=max(0,S−a−b), C=dA+dB−U. Claim all5. U>0 held even accurate.

## Independent expected synthetic result and counterexample
10,9,7,3,5 =>3,6,4,0,15; exact claims but uncovered4 held. Dedicated excess not transferable.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional count metadata only. No actual flora, stock, procurement, pricing, substitution advice or actions.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
