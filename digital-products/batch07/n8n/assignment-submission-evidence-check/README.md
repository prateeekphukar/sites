# Assignment submission evidence readiness

**Category:** Student planning • **Manual only** • **Synthetic starter**

Check provided versioned assignment records for every rubric and attachment reference plus a matching submission receipt reference. Flag unknown, duplicate, missing or stale records; no homework or submit operation.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import the supplied `workflow.json` through the editor's workflow menu. Confirm Manual Trigger → Synthetic fixture (Code v2) → Check versioned records (Code v2).
2. Keep inactive and inspect both Code nodes. Execute manually and review the final node's JSON. No credentials, destinations, automatic triggers or actual account changes.
3. Fallback if import is rejected: recreate those three built-in nodes, set both Code nodes to JavaScript / Run Once for All Items, copy their respective `jsCode` values from the JSON, and connect them left to right. Run with synthetic input.
4. Input and execution output may be retained in n8n. Use authorized private data only after evaluating retention, permissions and safe testing.

## Configuration
Specify UTC-minute `asOf`, definitions with unique assignmentId, current version, distinct nonempty rubrics and attachments ID arrays. Each synthetic submission has submissionId, assignmentId, version, rubricRefs/attachmentRefs as `{id,ref}` arrays, receipt object `assignmentId`, `version`, `ref`, `receivedUtc` (UTC-minute, not future).

## Expected fixture result
S1 evidence-record ready; S2 stale version, missing rubric/attachment and receipt; S3 wrong receipt version. 1 ready, 2 follow-up; zero actual submissions or grades.

## Limits and safeguards
Checks supplied metadata and references only; does not read attachments, assess the rubric, authenticate submission receipts, confirm acceptance by school, write homework, grade or submit work.

## Verification
Offline Node VM tests verify imported-format JSON structure, node versions, connections, exact embedded fixtures and business code outputs plus negative cases. Actual n8n import/runtime is **not verified**: no n8n executable or instance was available. Original logic and diagram.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelope](https://docs.n8n.io/data/data-structure/)
