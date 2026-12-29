# Receipt normalization with exact minor units

**Category:** Bookkeeping • **Local/synthetic starter** • **Manual only**

Normalize valid receipt rows into integer minor units and lowercase categories. Group totals by supported currency. Invalid and duplicate-ID receipts are held, not silently dropped or merged.

![Workflow diagram](diagram.svg)

## Setup

1. Open your own compatible n8n instance and create a blank workflow. Import the included `workflow.json` from the workflow menu (UI label varies by n8n version).
2. Confirm exactly three built-in nodes appear: Manual Trigger → Synthetic fixture (Code v2, JavaScript) → Normalize and hold (Code v2, JavaScript).
3. Keep this flow inactive; click Execute Workflow to run the fixture after inspecting both Code nodes. Open the terminal Code node's JSON output. There are no credentials or destinations.
4. If the runtime rejects the import, create those three nodes manually in that order, set both Code nodes to Run Once for All Items, and copy the corresponding `jsCode` fields from the JSON. Re-run only on your own test instance.
5. n8n can retain workflow inputs and outputs in execution history. Keep synthetic fixtures or configure appropriate retention and permissions before introducing any authorized real data. Do not import into production automatically.

## Configuration

In Synthetic fixture, edit `rows` with fields `id`, `date` (YYYY-MM-DD), `currency`, `amount` (decimal string), and `category`. Use only USD, EUR, GBP, INR, CAD or AUD (two-decimal currencies). Input cap: 10,000 rows. Amount string must be positive, at most seven whole digits and at most two fractional digits.

## Expected default output

3 accepted, 3 held. USD total **1950** minor units (19.50); INR **12000** (120.00). The extra-precision R4 and both copies of R5 are held.

## Limitations

No accounting journal creation, OCR, tax rules, FX, refunds or currency conversions. This is an input-quality report, not bookkeeping reconciliation. Keep raw receipt images outside n8n. Currency list is deliberately narrow.

## Verification

The JSON structure, node IDs, types, versions, connection endpoints, and JavaScript output envelope were checked. The fixture and exact embedded business logic were executed under an offline Node.js VM harness, including invalid-input cases. n8n itself was not installed in the available environment: import and live n8n execution are **not verified**. No production data or accounts accessed. Original workflow logic; official n8n guidance was used only for compatibility.

[Workflow import and export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/) · [Data structure](https://docs.n8n.io/data/data-structure/)
