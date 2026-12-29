# Recorded asset usage scope review

**Category:** Creator operations • **Manual only** • **Synthetic starter**

Compare planned use against a supplied permission record's asset ID, version, channels, date range and current/withdrawn status. Duplicate/conflicting records or missing scope produce human hold.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import the supplied `workflow.json` through the editor's workflow menu. Confirm Manual Trigger → Synthetic fixture (Code v2) → Compare supplied permission scope (Code v2).
2. Keep inactive and inspect both Code nodes. Execute manually and review the final node's JSON. No credentials, destinations, automatic triggers or actual account changes.
3. Fallback if import is rejected: recreate those three built-in nodes, set both Code nodes to JavaScript / Run Once for All Items, copy their respective `jsCode` values from the JSON, and connect them left to right. Run with synthetic input.
4. Input and execution output may be retained in n8n. Use authorized private data only after evaluating retention, permissions and safe testing.

## Configuration
Permissions need unique permissionId, assetId, version, channels array of distinct explicit matching labels, validFrom/validTo inclusive ISO dates, recordStatus current/withdrawn. Planned rows need unique usageId, permissionId, assetId/version, channel and plannedDate. Rows with duplicated permission ID are held even if records agree.

## Expected fixture result
U1 recorded scope matches on end date; U2 version/channel/date mismatch; U3 withdrawn; U4 duplicate permission IDs; U5 missing. One record match, four holds; no authorization or publication.

## Limits and safeguards
This checks input fields, not creator ownership, legal license, actual authority, trademark, rights, distribution terms, derivative rights, geographic terms or permissions. Human review of original provenance and applicable terms remains necessary. Never publish merely because rows match.

## Verification
Offline Node VM tests verify imported-format JSON structure, node versions, connections, exact embedded fixtures and business code outputs plus negative cases. Actual n8n import/runtime is **not verified**: no n8n executable or instance was available. Original logic and diagram.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelope](https://docs.n8n.io/data/data-structure/)
