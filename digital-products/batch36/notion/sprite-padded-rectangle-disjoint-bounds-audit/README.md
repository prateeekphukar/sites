# Padded Rectangle Disjoint Bounds Evidence Review

Product ID: B36-N03

Audit abstract padded half-open rectangles and independent bounds/overlap claims; no actual atlas generation or images.

**Workflow:** Declare rectangles → Expand padding → Intersect envelopes → Compare bounds

## Import and configure
1. Import this Markdown and data.csv separately into a fresh Notion page/database; link database. Native import unverified.
2. Row Title, exact alias/version/unit and ordered claim strings Text. Numeric fields may be Number after checking blank and explicit zero preserved. Outcome manual Select, no automatic calculation or actual file access.
3. Combined fictional CSV illustrative only; retain required groups and independent metadata separately. Re-check each claim and underlying arithmetic whenever records change; unclassified separate.
4. Optionally convert original cover.svg to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Version | Text |
| Atlas W | Text |
| Atlas H | Text |
| A x | Text |
| A y | Text |
| A w | Text |
| A h | Text |
| A p | Text |
| B x | Text |
| B y | Text |
| B w | Text |
| B h | Text |
| B p | Text |
| Claim A bounds | Text |
| Claim B bounds | Text |
| Claim area | Text |
| Claim A fits | Text |
| Claim B fits | Text |
| Claim disjoint | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare positive atlasW/H and exactly two abstract rectangles, x/y nonnegative integers, w/h positive integers, padding p nonnegative integer px, independent claimed expanded boundaries [xmin,ymin,xmax,ymax] half-open and area≥0. Same version/unit.
2. Validate one complete record per key with unique admin/evidence ID, exact scope, both rectangle fields and claims; no blank/duplicate/unknown invalid. Bounds may be signed in observed claims. Do not clip out-of-atlas.
3. Expand each rectangle to [x−p,y−p,x+w+p,y+h+p). Check all xmin/ymin≥0 and xmax≤atlasW,ymax≤atlasH. Compute intersection width=max(0,min(xmax)−max(xmin)), height similarly; area=product. Half-open edge touch gives zero. Compare independent expanded bounds, each rectangle fit flag A_fits/B_fits, disjoint flag (area=0), AND area; verified only exact claims AND both padded bounds inside AND area=0. No actual packing/generation, engine or safety claim.

## Suggested manual views
- Exact scope/version and required group, original records separately retained.
- Held and specific geometry/order diagnostics; missing/unknown keys kept separate, no engine compatibility claims.

## Independent example proof
A [0,0,20,16]; B x22→[20,0,40,16] touch0; x21→[19,0,39,16] width1 height16 area16. G3 bounds wrong; G4 x−1 outside.

- Original synthetic numeric geometry and frame aliases only. No actual art, protected images, media, game assets, file access, image manipulation, rendering, animation engine/runtime compatibility, actual application behavior or external actions.
- Exact declared scope/version/unit px or ms and explicit coordinate/interval conventions. Integer inputs where required; reject booleans/nonfinite/fractions, invalid/missing fields. True blank ignored; populated unknown/unlinked separate unclassified held, known required key missing admin retained. Duplicate/unknown/conflicting records held; zero not blank.
- Compare every independent claim and required gate, not only aggregate count/duration/area. Preserve valid signed/outside diagnostics where explicitly allowed; never clamp invalid positions. Null unknown/undefined. No fabricated evidence or actual file/system claims.

Portable Markdown/CSV kit only, no native integration, assets, rendering or runtime operation.
