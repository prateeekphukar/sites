# Handoff exception remediation review

**Category:** Client delivery • **Manual only** • **Synthetic starter**

Surface handoff exception remediation blockers, missing evidence, independent retest ownership, current release-version mismatch and failed/pending retest outcomes. Distinguish completed evidence records from actual closure.

![Workflow diagram](diagram.svg)

## Setup
1. In your own test n8n instance, create a blank workflow and select Import JSON in the workflow menu. Import `workflow.json`, inspect the three nodes: Manual Trigger → Synthetic fixture (Code v2) → Check closure and retest (Code v2).
2. Leave inactive. Click Execute Workflow manually. Inspect the last node JSON. No credentials, automatic triggers, outside destinations or actual actions.
3. If import fails, create the same three built-in nodes, select JavaScript / Run Once for All Items in both Code nodes, and paste the respective `jsCode` fields from the JSON. Connect left to right and execute manually.
4. Use synthetic test input first. n8n may retain node inputs and outputs in its execution history; use authorized data only in a private instance with suitable retention and access controls.

## Configuration
Current `releaseVersion`, `asOf` date, `requireIndependentRetest` Boolean. Each unique exception id requires owner, corrective action, due date, state open/remediated, closureEvidence reference, retestOwner, retestOutcome pending/pass/fail and retestVersion. Missing evidence or nonpass results trigger follow-up; optional independence check compares pseudonymous owner IDs.

## Expected result
E2 evidence ready for human review; E1 overdue open; E3 same remediation/retest owner and stale retest version; E4 missing closure evidence and failed retest. No closure performed.

## Limits and safeguards
Checks recorded metadata only; references not opened and outcomes not independently confirmed. No worker assessment, reassignment, actual acceptance or close action.

## Verification
Offline test harness verified workflow JSON shape, connections, built-in types and versions, output item envelope and exact embedded fixture plus logic, including edge cases. Actual n8n import/runtime is **not verified**; no local n8n executable or instance was available. Original code and diagram; official n8n documentation only for compatibility.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelopes](https://docs.n8n.io/data/data-structure/)
