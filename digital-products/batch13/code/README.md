# Batch 13 • Offline JS metadata review

Six original dependency-free Node.js CLI utilities, each with runnable module, synthetic fixture, independently authored full expected output, guide and original SVG. Keep shared common.mjs, run.mjs, test.mjs with folders.

- [Product photo shot variant coverage](product-photo-shot-variant-coverage/README.md) — Review distinct required product shot keys against evidenced capture aliases, separately from optional shots.
- [Photo selected export variant reconcile](photo-selected-export-variant-reconcile/README.md) — Review approved source alias/version and required rendition specifications against supplied observed export metadata.
- [Subtitle cue interval conflict audit](subtitle-cue-interval-conflict-audit/README.md) — Audit overlaps among recorded integer millisecond timing intervals within a declared track/version and media duration.
- [Subtitle localization cue mapping coverage](subtitle-localization-cue-mapping-coverage/README.md) — Check strict one-to-one human-supplied mapping of source and target cue inventory IDs at specified versions, without translating content.
- [Print raster effective density check](print-raster-effective-density-check/README.md) — Calculate directional effective pixels per inch from supplied effective pixel counts and placed physical dimensions against a user-defined threshold.
- [Print page trim bleed margin reconcile](print-page-trim-bleed-margin-reconcile/README.md) — Compare supplied signed trim/bleed page-box coordinates against required dimensions, explicit tolerance and four individual minimum bleed values.

## Run and check

`node run.mjs product-photo-shot-variant-coverage product-photo-shot-variant-coverage/sample.json`

`node --test test.mjs` — 65 actual tests passed, including six full CLI fixture comparisons, negative tests, held evidence, nested and touching intervals, strict one-to-one mapping, exact decimal PPI threshold and signed directional trim/bleed arithmetic. No actual media/art/transcripts, external action, processing or compliance claims.
