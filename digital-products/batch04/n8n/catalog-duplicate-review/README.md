# Catalog key duplicate review

**Category:** Catalog • **Local/synthetic starter** • **Manual only**

Group rows sharing the same normalized supplier and SKU. Normalize Unicode compatibility characters, trim/collapse whitespace, fold lowercase. Explicitly preserve candidate groups and standalone records, never auto-delete.

![Workflow diagram](diagram.svg)

## Setup

1. Open your own compatible n8n instance and create a blank workflow. Import the included `workflow.json` from the workflow menu (UI label varies by n8n version).
2. Confirm exactly three built-in nodes appear: Manual Trigger → Synthetic fixture (Code v2, JavaScript) → Group candidate duplicates (Code v2, JavaScript).
3. Keep this flow inactive; click Execute Workflow to run the fixture after inspecting both Code nodes. Open the terminal Code node's JSON output. There are no credentials or destinations.
4. If the runtime rejects the import, create those three nodes manually in that order, set both Code nodes to Run Once for All Items, and copy the corresponding `jsCode` fields from the JSON. Re-run only on your own test instance.
5. n8n can retain workflow inputs and outputs in execution history. Keep synthetic fixtures or configure appropriate retention and permissions before introducing any authorized real data. Do not import into production automatically.

## Configuration

Edit `rows` (up to 10,000) with non-empty `supplier` (≤120 chars) and `sku` (≤100 chars). The supplier and SKU form a two-field key, so same SKU from a different supplier is independent.

## Expected default output

Two duplicate groups from rows [1,2] and [4,5], one standalone row 3, and one held blank key row 6. `deleted` stays 0.

## Limitations

Equality only after normalization; NFKC/case folding can collapse legitimate distinct SKUs. Treat results as review candidates, never automatic merges. No live catalog connection, inventory update or scraping.

## Verification

The JSON structure, node IDs, types, versions, connection endpoints, and JavaScript output envelope were checked. The fixture and exact embedded business logic were executed under an offline Node.js VM harness, including invalid-input cases. n8n itself was not installed in the available environment: import and live n8n execution are **not verified**. No production data or accounts accessed. Original workflow logic; official n8n guidance was used only for compatibility.

[Workflow import and export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
