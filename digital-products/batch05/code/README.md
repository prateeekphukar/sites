# Peedeefff operations JavaScript utility kits — batch 05

Five original, dependency-free Node.js utilities intended for users managing packaging, supplier quotes, internal stock identifiers, service deadlines and client acceptance evidence. Each is a different functional workflow; no recolors or repeated items. Use the synthetic input and expected output before adapting a private file.

## Run locally

From this folder (Node.js 18+; actual QA on 24.24.0):

```sh
node run.mjs box-fit box-fit/sample.json
node run.mjs landed-tiers landed-tiers/sample.json
node run.mjs sku-checksum sku-checksum/sample.json
node run.mjs sla-deadline sla-deadline/sample.json
node run.mjs acceptance-evidence acceptance-evidence/sample.json
node --test test.mjs
```

The commands read only the JSON file explicitly named on the command line (≤1 MB) and emit JSON to stdout. There are no network calls, credentials, transactions, external file modifications or actual approvals. Input errors exit nonzero.

| Kit | Practical job | Output |
|---|---|---|
| [Box fit](box-fit/README.md) | Compare rectangular item grids in a packaging interior | Estimated best uniform orientation and usable volume |
| [Landed tier comparison](landed-tiers/README.md) | Compare purchase quantities and explicitly supplied quote costs | Exact minor-unit totals, surplus and per-unit fractions |
| [SKU checksum](sku-checksum/README.md) | Add a simple check suffix to internal identifiers | Human-readable internal labels and check status |
| [SLA deadline](sla-deadline/README.md) | Count working minutes inside explicitly supplied UTC/offset windows | Calculated UTC deadline or stated shortfall |
| [Acceptance evidence](acceptance-evidence/README.md) | Screen whether declared passing checks have evidence references | Missing-reference and status flags, no approval |

Each kit includes original code, example data, CLI-generated expected output, guide and accessible original SVG workflow illustration. The modules export `run(input)` for local reuse. The checksum is not a regulated barcode, the packing estimate not an engineering guarantee, the quote comparison not a tax/duty estimate, the SLA tool not a contractual determination, and the evidence checker not verification of evidence.

**Verification:** 36/36 Node tests passed (30 behavior/edge cases, five actual sample CLI outputs, one rejected invalid command). Other runtimes, physical packaging tests, live supplier accounts, calendar data, and real evidence were not tested.
