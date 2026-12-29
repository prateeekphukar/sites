# Three segment rational rounding drift audit

**Manual only • Synthetic starter • Inactive**

Independent segment versus aggregate rounding.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope recordAlias, revision, unit "frame", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope recordAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Literal identifiers 1–80 characters, initial alphanumeric, remainder alphanumeric/underscore/hyphen; wildcard/blank rejected. Arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held. Rates as exact numerator/denominator integers; derived milliseconds are whole half-up rounded using quotient/remainder. Bounded products below JS safe integer limit.

## Configuration
rates exactly src/dst independent N1..60000,D1..1001; three distinct segmentAlias and positions1..3, F0..1000000. For each F numerator F×src.D×dst.N, denominator src.N×dst.D; q=floor(n/d),rem=n mod d, round=q+(2rem>=d). Independently evidenced segmentClaims each rounded value by position/alias. Aggregate round(sum F×ratio); sum per rounds, delta sum−aggregate. Claim all3 aggregates and separate segment values.

## Independent expected synthetic result and counterexample
24/1→30/1 F2,2,2 gives rounded3,3,3 sum9 aggregate8 delta1. Aggregate claim9 wrong.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Symbolic numeric metadata only. No actual music/audio/video, files/content, generation, edits, external actions, network, credentials or activation.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
