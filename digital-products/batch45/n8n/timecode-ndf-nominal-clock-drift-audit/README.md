# NDF nominal clock drift audit

**Manual only • Synthetic starter • Inactive**

Compare symbolic nominal and rational elapsed milliseconds.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope recordAlias, revision, unit "frame", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope recordAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Literal identifiers 1–80 characters, initial alphanumeric, remainder alphanumeric/underscore/hyphen; wildcard/blank rejected. Arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held. Rates as exact numerator/denominator integers; derived milliseconds are whole half-up rounded using quotient/remainder. Bounded products below JS safe integer limit.

## Configuration
mode NDF; nominal24/30/60, actualN=nominal×1000,actualD1001; F0..1000000; nominalMs=half-up(F×1000/nominal),actualMs=half-up(F×actualD×1000/actualN),drift=actual−nominal. Claim all3.

## Independent expected synthetic result and counterexample
108000 at nominal30:3600000 nominal ms,3603600 actual ms,3600 drift. Drift0 wrong.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Symbolic numeric metadata only. No actual music/audio/video, files/content, generation, edits, external actions, network, credentials or activation.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
