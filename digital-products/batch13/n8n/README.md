# Peedeefff n8n workflow library — Batch 13

Six original manual, inactive evidence-review starters for photo capture/export, subtitle metadata and print geometry records.

- [Product shot metadata variant coverage](product-photo-shot-variant-coverage/README.md) — Photo metadata
- [Selected export rendition metadata reconciliation](photo-selected-export-variant-reconcile/README.md) — Photo metadata
- [Subtitle cue interval conflict metadata audit](subtitle-cue-interval-conflict-audit/README.md) — Subtitle metadata
- [Subtitle localization cue mapping coverage](subtitle-localization-cue-mapping-coverage/README.md) — Subtitle metadata
- [Placed raster effective density comparison](print-raster-effective-density-check/README.md) — Print metadata
- [Print page trim and bleed geometry reconciliation](print-page-trim-bleed-margin-reconcile/README.md) — Print metadata

All use Manual Trigger v1 and two Code v2 nodes, no credentials or external actions. Each includes workflow JSON, synthetic fixture, original graphic and detailed setup. Actual n8n import/runtime unverified. Run `node --test test-workflows.cjs` for offline embedded logic, exact sample arithmetic, topology and negative tests. No media processing, file operations, translations, audio sync evaluation or print quality certification.

Official documentation: [import/export](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/) · [Code v2](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/).
