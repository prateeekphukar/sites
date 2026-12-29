# Freelance rate version window minute split

**Manual only • Synthetic starter • Inactive**

Compute exact rate-version interval split into fictional points only, no monetary charges, actual contracts or recommendations.

![Workflow diagram](diagram.svg)

## Setup
1. In a private authorized test n8n instance import workflow.json via editor workflow menu; keep inactive. Verify Manual Trigger v1 → Synthetic fixture Code v2 JavaScript Run Once for All Items → Review Code v2 same mode.
2. Execute only the supplied synthetic fixture and compare output against expected result below. No credentials, API, external request, data capture, file action, scheduling, messaging, payroll, invoice, contract or payment nodes.
3. If import fails, manually recreate the three built-in nodes and paste the two jsCode strings. Native import/runtime not verified.
4. Adapt only with authorized synthetic metadata. One JSON envelope; bounded arrays (10,000 each); identifiers exact trimmed nonblank aliases up to 80 chars. Cutoff and scope.effectiveAt are explicit ISO minute timestamps offset/Z, effectiveAt ≤ cutoff. Evidence observation time within these inclusive bounds. Synthetic minute offsets are not actual local dates or timezone/DST calculations.

## Configuration
scope sessionAlias/clientAlias/projectAlias/scopeRevision/version/scopeRef/effectiveAt; declaredSessions exactly one sessionRowId/sessionRef/same scope/start/end whole 0..2880 positive half-open/windowInventoryComplete true; rateWindows exactly two distinct rateVersion/same scope/start/end positive half-open/pointsPerMinute integer0..1e6/evidenceRef/observedAt; breakdownRecords zero or one recordId/evidenceRef/same scope/totalPoints whole 0..2880000000/breakdown exactly two records rateVersion/minutes/points/evidenceRef each distinct/observedAt. Clip windows to session, union and overlap; require exactly one coverage per minute. No total if gap/overlap. Independent record optional; if provided must match each version minute/points and total.

## Independent expected synthetic result and counterexample
Session[0,60), V1[0,30) 2 pts/min and V2[30,60) 3: contributions60+90=150, union60 gaps0 overlaps0. Latest-rate-only180 is wrong; same raw summed lengths with overlap cannot prove coverage.

Review reason, route and reviewRequired. Known demanded synthetic scope retained in result even if its administrative evidence missing. Invalid or ambiguous input never implies zero or approval. A match is narrow supplied-record arithmetic, not actual authorization or a recommendation.

## Limits
Record arithmetic only; no real workers/customers, tracking capture, surveillance, payroll, labor law, tax, actual invoice/charge/contract/payment, pricing recommendations, selection of rounding or carry policy, calendar or communication. Fictional points are not monetary units. No external access or actions.

## Verification
Offline tests included in parent test-workflows.cjs, including explicit weaker-rule comparator counterexamples (not verbatim historical code). Run node --test test-workflows.cjs from category root. Actual native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
