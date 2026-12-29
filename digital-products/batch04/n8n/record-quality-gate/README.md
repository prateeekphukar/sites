# Configurable JSON record quality gate

**Category:** Data quality • **Local/synthetic starter** • **Manual only**

Validate JSON objects against a configurable scalar field schema. Report row numbers, rule names, reasons and extra field counts; never echo input values.

![Workflow diagram](diagram.svg)

## Setup

1. Open your own compatible n8n instance and create a blank workflow. Import the included `workflow.json` from the workflow menu (UI label varies by n8n version).
2. Confirm exactly three built-in nodes appear: Manual Trigger → Synthetic fixture (Code v2, JavaScript) → Check field rules (Code v2, JavaScript).
3. Keep this flow inactive; click Execute Workflow to run the fixture after inspecting both Code nodes. Open the terminal Code node's JSON output. There are no credentials or destinations.
4. If the runtime rejects the import, create those three nodes manually in that order, set both Code nodes to Run Once for All Items, and copy the corresponding `jsCode` fields from the JSON. Re-run only on your own test instance.
5. n8n can retain workflow inputs and outputs in execution history. Keep synthetic fixtures or configure appropriate retention and permissions before introducing any authorized real data. Do not import into production automatically.

## Configuration

Edit `schema` (1–50 named rules). Each rule needs `type` (string, boolean, integer, number) and Boolean `required`. Numeric rules may use `min`; string rules may use `allowed` array. Add up to 10,000 objects to `rows`. Optional null/missing fields pass; required blank, null, or absent values fail.

## Expected default output

2 accepted, 3 held. Row 2 quantity is string rather than integer, row 3 category is outside the allowed list, row 4 sku is missing. Row 5 extra field generates one warning but is accepted.

## Limitations

Scalars only; no nested paths, dates, cross-field relationships or automatic edits. Extra fields are warnings, not failures. Report rule/field names are not input values; the fixture node itself is still visible in execution history.

## Verification

The JSON structure, node IDs, types, versions, connection endpoints, and JavaScript output envelope were checked. The fixture and exact embedded business logic were executed under an offline Node.js VM harness, including invalid-input cases. n8n itself was not installed in the available environment: import and live n8n execution are **not verified**. No production data or accounts accessed. Original workflow logic; official n8n guidance was used only for compatibility.

[Workflow import and export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
