# Cycle phase circular distance audit

**Manual only • Synthetic starter • Inactive**

Modular phases and shortest circular distance on a declared cycle.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope scheduleAlias, revision, unit "ms", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope scheduleAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Aliases trimmed nonblank up to 80 chars; arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records one scope row: distinct nonblank screenA and screenB aliases, cycle positive≤1000000 ms; tolerance whole0..floor(cycle/2). observations exactly two rows each with independent recordId/evidenceRef distinct from each other, root record and claim, explicit screenAlias matching exactly one declared alias, elapsed whole0..1000000 ms. phase=elapsed mod cycle, raw=absolute phase difference, circular=min(raw,cycle−raw); tolerance inclusive. Claim both screen aliases, phases,rawDistance,circularDistance,withinTolerance. Same screen twice, unknown screen, reused evidence and above-half-cycle tolerance are held.

## Independent expected synthetic result and counterexample
Independent SCREEN-A elapsed59500 and SCREEN-B elapsed500 on60000 cycle gives raw59000, circular1000; tolerance1000 passes,999 held even exact claim.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Fictional signage metadata only. No actual advertisements, devices, scheduling, audience monitoring, financial claims, playback evidence, or external action.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
