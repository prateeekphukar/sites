---
kit_id: "photo-selected-export-variant-reconcile-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Source alias SRC-A, approved version V2, reference APP2.

| Required rendition | Version | Format | Width × height px | Ref |
|---|---|---|---|---|
| square | V2 | PNG | 1200×1200 | REQ-square |
| landscape | V2 | JPG | 1600×900 | REQ-landscape |
| thumb | V2 | PNG | 300×300 | REQ-thumb |

| Export | Source/version | Variant | Format | Width × height px | Asset alias | Ref |
|---|---|---|---|---|---|---|
| E1 | SRC-A/V2 | square | PNG | 1200×1200 | ASSET-E1 | EV-E1 |
| E2 | SRC-A/V2 | landscape | JPG | 1600×901 | ASSET-E2 | EV-E2 |
| E3 | SRC-A/V1 | thumb | PNG | 300×300 | ASSET-E3 | EV-E3 |
| E4 | SRC-A/V2 | extra | PNG | 500×500 | ASSET-E4 | EV-E4 |

Expected: square matched; landscape dimension mismatch (one pixel matters); thumb stale version held; extra unrelated outside scope. **1 of 3 distinct required variants matched recorded metadata, 2 held; 1 extra.** Duplicate E1 or repeated square record holds square; swapping width/height is not approved; an additional identical old-version thumb export still does not count. No actual media accessed, resized or assessed.

## Related templates
- [[Templates/Approved Source Register|Approved Source Register]]
- [[Templates/Required Rendition Inventory|Required Rendition Inventory]]
- [[Templates/Observed Export Evidence|Observed Export Evidence]]
- [[Templates/Export Variant Review|Export Variant Review]]
- [[Home]]
