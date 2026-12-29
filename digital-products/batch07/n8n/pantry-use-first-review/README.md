# Pantry label-date review queue

**Category:** Household organization • **Manual only** • **Synthetic starter**

Make a review queue from recorded pantry label dates and quantities, with passed or approaching dates first. Put unknown/unclassified dates, invalid records and zero-quantity rows into separate lists.

![Workflow diagram](diagram.svg)

## Setup
1. In a private test n8n instance, create a blank workflow and import the supplied `workflow.json` through the editor's workflow menu. Confirm Manual Trigger → Synthetic fixture (Code v2) → Review recorded label dates (Code v2).
2. Keep inactive and inspect both Code nodes. Execute manually and review the final node's JSON. No credentials, destinations, automatic triggers or actual account changes.
3. Fallback if import is rejected: recreate those three built-in nodes, set both Code nodes to JavaScript / Run Once for All Items, copy their respective `jsCode` values from the JSON, and connect them left to right. Run with synthetic input.
4. Input and execution output may be retained in n8n. Use authorized private data only after evaluating retention, permissions and safe testing.

## Configuration
Set `asOf` date and `soonDays` threshold 0–365. Unique id, item, numeric quantity 0–1,000,000, unit string, `labelType` best-before/use-by and exact labelDate YYYY-MM-DD. Unknown label types or null/blank dates are reviewed separately; do not guess dates.

## Expected fixture result
A review because recorded date passed, B review because label date is within 7 days; C later; D unknown; E empty; F invalid date. No edibility or disposal conclusion.

## Limits and safeguards
Label records may be wrong or differ by jurisdiction or product. Never infer safety, quality or edibility, consumption order, disposal, storage or expiry from this tool. Check the actual label and applicable authoritative guidance. No unit conversions or inventory changes.

## Verification
Offline Node VM tests verify imported-format JSON structure, node versions, connections, exact embedded fixtures and business code outputs plus negative cases. Actual n8n import/runtime is **not verified**: no n8n executable or instance was available. Original logic and diagram.

[Import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger v1](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data envelope](https://docs.n8n.io/data/data-structure/)
