# Fabric Count Asymmetric Margin Evidence Review

Product ID: B31-N01

Compare supplied synthetic stitch-count arithmetic and asymmetric margins against declared piece dimensions; no cutting or fit guidance beyond numeric records.

**Workflow:** Declare counts → Ceiling each axis → Add four margins → Compare dimensions

## Import and configure
1. Import Markdown and data.csv separately to a new Notion page/database and link. Native import unverified.
2. Row Title, exact aliases/flags Text. Numeric counts/mm dimensions may be Number after checking blanks and explicit zero. Outcome manual Select annotation, no formula or actual procurement.
3. Combined fictional CSV repeats expected scope per recorded row. Retain authoritative expected and independently measured record data separately, never double count repeated group requirements. Review arithmetic after any change; unclassified separate.
4. Optionally convert original cover.svg to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Stitches W | Text |
| Stitches H | Text |
| Count | Text |
| Over | Text |
| Left mm | Text |
| Right mm | Text |
| Top mm | Text |
| Bottom mm | Text |
| Piece W mm | Text |
| Piece H mm | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare one fictional design count and piece record per known key, W/H stitches integers1..1000, count threads/inch integer1..100, over exactly1 or2, L/R/T/B integer mm0..1000 and piece W/H integer mm1..10000. No pattern, image, material or cutting instructions.
2. Validate complete exact scope, unique record/admin/evidence ID, all bounds and integers, no bool/blank/fraction/unsupported unit. Missing or duplicate held; no axis swapping or inferred margin.
3. Compute exact base numerator per axis stitches×over×254; denominator=count×10. Ceiling each base fraction to whole mm without premature rounding. requiredW=ceil(baseW)+L+R, requiredH=ceil(baseH)+T+B. Signed dimension delta piece−required on each axis. Verified numeric comparison only when both deltas≥0, not area pooling or rotation; unknown held null. Not actual fit, cutting or material advice.

## Suggested manual views
- Group by exact fictional required key and scope; compare independent records, preserve units.
- Held/invalid and scope-specific diagnostics; separate unclassified and missing admin.

## Independent example proof
100×2×254/280=181.428..., ceil182; 60×2×254/280=108.857..., ceil109. Required232×149; G2 delta−1,+1 held.

- Original fictional stitch count, abstract color/lot and rectangular grid metadata only. No actual protected pattern, brand, image, customer or actual material data. No cutting, buying, selection, construction, fit guarantee, safety or external actions.
- Read-only supplied arithmetic; exact scope, declared units and integer bounds, reject booleans, fractional/nonfinite values where whole input required. Empty object ignored; populated unknown/unlinked record separately unclassified held, known required key missing admin retained. Duplicate/conflict/invalid/missing held, explicit zero distinct from blank.
- Never substitute pooled diagnostic for individual exact constraints, or total area for axis/coverage/coordinate checks. Unknown arithmetic null, valid derived diagnostics distinct from verified. No actual craft recommendation, purchase or action.

Portable Markdown/CSV source only; no native integration, actual pattern or craft/material advice.
