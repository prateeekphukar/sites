# Two resource grid slot intersection audit

**Manual only • Synthetic starter • Inactive**

Abstract two-resource half-open window intersection only.

![Workflow diagram](diagram.svg)

## Setup
1. Import workflow.json in a private authorized n8n test instance; keep inactive. Manual Trigger v1 → Synthetic fixture Code v2 → Review Code v2, JavaScript Run Once for All Items.
2. Execute only the synthetic fixture and compare output below. No live inputs, services, credentials, or other nodes.
3. If import fails, recreate the three built-in nodes and paste jsCode. Native import/runtime unverified.
4. One JSON envelope. Scope caseAlias, revision, unit "min", version, scopeRef, effectiveAt; cutoff and evidence timestamps explicit ISO minutes with offset or Z; inclusive effectiveAt through cutoff. All input and separate claim rows require identical scope caseAlias/revision/unit/version, distinct recordId and evidenceRef, observedAt. Literal identifiers 1–80 characters, initial alphanumeric, remainder alphanumeric/underscore/hyphen; wildcard/blank rejected. Arrays bounded 10000. Whole integers only. Blank never zero. Malformed envelope rejected; invalid record held.

## Configuration
duration/grid positive whole≤1000000 min, offset whole0..1000000 (arbitrary nonnegative origin, not necessarily below grid step); windows exactly2 independently evidenced distinct resourceAlias roles staff/station, start/end whole0..1000000 start<end. lo=max starts, hi=min ends, start=offset+k grid k≥0, require start>=lo and finish<=hi. Count endpoints null if empty; claim all5.

## Independent expected synthetic result and counterexample
[10,90),[25,100),D30,g15,o0 ->lo25 hi90 count3 earliest30 latest60; D70 zero count with explicit null endpoints.

Review metrics, claimsMatch, route, reason and reviewRequired. A match means only supplied fictional record arithmetic is consistent.

## Limits
Synthetic metadata only. No actual service, chemical or health duration advice, actual clients/staff/calendars, real booking, actions, network, credentials or activation.

## Verification
Run `node --test test-workflows.cjs` from parent directory. Tests execute actual embedded code in offline Node VM and compare independent predicted values. Native n8n import/runtime not verified. Original code and SVG. Official [workflow import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
