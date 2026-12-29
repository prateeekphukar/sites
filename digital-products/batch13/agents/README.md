# Batch 13 • Portable agent packs

Six independent read-only review definitions. Each includes system instructions, strict JSON schemas, fictional input and expected output, evaluation rubric, four planned behavior cases, original workflow diagram, and deployment limitations. No model or live host was executed.

- [Product Photo Shot Variant Coverage](product-photo-shot-variant-coverage/SYSTEM.md) — Compare explicit required SKU/variant/angle/role/version shot keys to unique documented capture and asset alias evidence.
- [Selected Photo Export Variant Reconcile](photo-selected-export-variant-reconcile/SYSTEM.md) — Compare explicitly approved source asset/version and required rendition format and dimensions to supplied observed metadata; no image editing.
- [Subtitle Cue Interval Conflict Audit](subtitle-cue-interval-conflict-audit/SYSTEM.md) — Audit recorded cue intervals within a declared track/version and explicit media duration using half-open integer milliseconds; no audio timing claim.
- [Subtitle Localization Cue Mapping Coverage](subtitle-localization-cue-mapping-coverage/SYSTEM.md) — Review explicit human-provided one-to-one source and target cue mappings against exact versioned metadata inventories; no translation.
- [Print Raster Effective Density Check](print-raster-effective-density-check/SYSTEM.md) — Compute directional effective PPI from user-supplied pixel counts and placed dimensions, compare to supplied threshold, no transformation or print guarantee.
- [Print Page Trim Bleed Margin Reconcile](print-page-trim-bleed-margin-reconcile/SYSTEM.md) — Compare explicit target trim dimensions and per-side minimum bleed against same-unit signed coordinate boxes with tolerance and version evidence.

Use a specialized host only with user authorization and read-only capabilities. No live service, actual music or audio/art/transcripts, translations, file edits/resizing or production/compliance guarantees.
