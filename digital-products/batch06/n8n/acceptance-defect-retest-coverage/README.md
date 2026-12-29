# Acceptance defect and versioned retest coverage

**Category:** Delivery quality • **Manual only** • **Synthetic starter**

Trace explicit requirements to unique required acceptance tests and linked defects. Check declared current-version passed test evidence and current-version defect retest evidence; any unmapped item blocks overall readiness.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Import `workflow.json`, inspect the three nodes: Manual Trigger → Synthetic fixture (Code v2) → Review acceptance coverage (Code v2).
2. Leave inactive. Click Execute Workflow manually. Inspect the last node JSON. No credentials, automatic triggers, outside destinations or actual actions.
3. If import fails, create the same three built-in nodes, select JavaScript / Run Once for All Items in both Code nodes, and paste the respective `jsCode` fields from the JSON. Connect left to right and execute manually.
4. Use synthetic test input first. n8n may retain node inputs and outputs in its execution history; use authorized data only in a private instance with suitable retention and access controls.

## Configuration
Supply `releaseVersion`, `requirements` (unique requirementId, nonempty unique test ID array; each test maps to one requirement), `rows` test evidence records with testId, testedVersion, outcome, evidenceRef; `defects` linked with defectId, requirementId, status, retestVersion, retestOutcome, evidenceRef. Completed defect status fixed/closed with current pass retest. References are recorded metadata only.

## Expected result
REQ1 current-version tests T1/T2 and retest D1 ready for review. REQ2 stale T3 and open D2 follow-up; REQ3 current T4 but stale D3 retest follow-up. Overall blockers present, releaseApproved false.

## Limits and safeguards
Not test execution, independent evidence inspection, defect resolution, legal acceptance, QA certification or release approval. An empty supplied defect list does not prove absence of defects; scope is supplied mappings only, not exhaustive quality.

## Verification
Offline test harness verified workflow JSON shape, connections, built-in types and versions, output item envelope and exact embedded fixture plus logic, including edge cases. Actual n8n import/runtime is **not verified**; no local n8n executable or instance was available. Original code and diagram; official n8n documentation only for compatibility.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelopes](https://docs.n8n.io/data/data-structure/)
