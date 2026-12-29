# Three request distinct station matching audit

**Manual only • Synthetic starter • Inactive**

Validate a fictional assignment claim using independently evidenced boolean matrix cells.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope caseAlias, revision, unit "count", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope caseAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Literal identifiers 1–80 characters, initial alphanumeric, remainder alphanumeric/underscore/hyphen; wildcard/blank rejected. Arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
records 3 distinct request aliases and 3 distinct station aliases, all six distinct. cells exactly9 unique request/station pairs explicit boolean allowed. observed exactly3 independently evidenced assignments, one each request/station, all known; enumerate distinct station permutations in request order and lexicographic order using the declared station list, not ASCII ordering. Claim count,lexFirst (null if none), eligible; disallowed claim held.

## Independent expected synthetic result and counterexample
A{X,Y},B{Y,Z},C{X,Z}: valid XYZ,YZX, count2 lexFirst XYZ; observed XYZ eligible. YXZ distinct but disallowed.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Synthetic metadata only. No actual service, chemical or health duration advice, actual clients/staff/calendars, real booking, actions, network, credentials or activation.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
