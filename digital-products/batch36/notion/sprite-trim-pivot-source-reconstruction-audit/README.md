# Trim Pivot Source Reconstruction Evidence Review

Product ID: B36-N02

Audit abstract source/crop coordinate consistency including valid source anchor outside local crop; no actual image editing.

**Workflow:** Declare source → Check crop bounds → Reconstruct anchors → No clamp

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
| Source W | Text |
| Source H | Text |
| Crop W | Text |
| Crop H | Text |
| Offset X | Text |
| Offset Y | Text |
| Source X | Text |
| Source Y | Text |
| Local X | Text |
| Local Y | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare abstract source W/H, crop W/H positive integer px, crop offset nonnegative integers, independently supplied source anchor and local anchor integer coordinates. Pixel convention source/crop half-open 0..W−1/0..H−1; local anchor can be signed/outside crop if exact source anchor remains valid.
2. Validate one independent record per key unique admin/evidence, exact version/unit, positive dims, offset+crop≤source each axis and source anchor in source bounds. Local integer signed allowed. Missing/duplicate/unknown/malformed held; no clamping.
3. Compute expected local=(sourceX−offsetX,sourceY−offsetY); independently reconstruct source=(localX+offsetX,localY+offsetY). Compare both directions exactly. Outside_crop flag based on expected local relative to crop pixel bounds, diagnostic not invalid if source anchor valid. Verified iff all checks/claims exact; no actual image editing or engine pivot semantics.

## Suggested manual views
- Exact scope/version and required group, original records separately retained.
- Held and specific geometry/order diagnostics; missing/unknown keys kept separate, no engine compatibility claims.

## Independent example proof
Expected local(16−6,35−8)=(10,27); y27 out of crop0..23 but source35 within40. G2 local23 reconstructs31, fail. G3 source40 invalid.

- Original synthetic numeric geometry and frame aliases only. No actual art, protected images, media, game assets, file access, image manipulation, rendering, animation engine/runtime compatibility, actual application behavior or external actions.
- Exact declared scope/version/unit px or ms and explicit coordinate/interval conventions. Integer inputs where required; reject booleans/nonfinite/fractions, invalid/missing fields. True blank ignored; populated unknown/unlinked separate unclassified held, known required key missing admin retained. Duplicate/unknown/conflicting records held; zero not blank.
- Compare every independent claim and required gate, not only aggregate count/duration/area. Preserve valid signed/outside diagnostics where explicitly allowed; never clamp invalid positions. Null unknown/undefined. No fabricated evidence or actual file/system claims.

Portable Markdown/CSV kit only, no native integration, assets, rendering or runtime operation.
