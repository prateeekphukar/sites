# Sprite Grid Row-Major Origin Evidence Review

Product ID: B36-N01

Audit supplied abstract rectangle grid capacity and indexed origin coordinates, no actual images or engine compatibility.

**Workflow:** Declare usable grid → Count full cells → Map zero index → Compare origin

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
| Unit | Text |
| W | Text |
| H | Text |
| Cell W | Text |
| Cell H | Text |
| L | Text |
| R | Text |
| T | Text |
| B | Text |
| Gap X | Text |
| Gap Y | Text |
| Index | Text |
| Claim cols | Text |
| Claim rows | Text |
| Claim cap | Text |
| Claim row | Text |
| Claim col | Text |
| Claim x | Text |
| Claim y | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare abstract atlas W/H and cell W/H positive integer px, asymmetric L/R/T/B and gaps X/Y nonnegative integer px, zero-based index>=0, independent claimed cols/rows/capacity,row,col,x,y. Same version/unit; no actual sprite art/assets.
2. Validate exactly one complete record with unique admin/evidence ID, exact scope/version/unit, legal integer bounds and combined margins ≤ dimension. If usable axis too small for complete cell, capacity axis0. Missing/duplicate/unknown or malformed held. No partial cells counted.
3. Compute usable width=W−L−R, height=H−T−B; cols=floor((usableW+gapX)/(cellW+gapX)), rows similarly, capacity=cols×rows. With index<capacity and positive cols, row=floor(index/cols), col=index mod cols; x=L+col×(cellW+gapX), y=T+row×(cellH+gapY). Check complete cell inside usable bounds. Invalid index origin null, retain valid grid diagnostics.
4. Compare every claimed independent field including origin, not only capacity. Exact match verified; mismatch held. No actual extraction, runtime/engine compatibility or images.

## Suggested manual views
- Exact scope/version and required group, original records separately retained.
- Held and specific geometry/order diagnostics; missing/unknown keys kept separate, no engine compatibility claims.

## Independent example proof
usable65×51, floor66/17=3 floor53/14=3, cap9. i5→r1,c2 x2+34=36 y1+14=15. i9 invalid.

- Original synthetic numeric geometry and frame aliases only. No actual art, protected images, media, game assets, file access, image manipulation, rendering, animation engine/runtime compatibility, actual application behavior or external actions.
- Exact declared scope/version/unit px or ms and explicit coordinate/interval conventions. Integer inputs where required; reject booleans/nonfinite/fractions, invalid/missing fields. True blank ignored; populated unknown/unlinked separate unclassified held, known required key missing admin retained. Duplicate/unknown/conflicting records held; zero not blank.
- Compare every independent claim and required gate, not only aggregate count/duration/area. Preserve valid signed/outside diagnostics where explicitly allowed; never clamp invalid positions. Null unknown/undefined. No fabricated evidence or actual file/system claims.

Portable Markdown/CSV kit only, no native integration, assets, rendering or runtime operation.
