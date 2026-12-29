---
kit_id: "scan-index-field-evidence-comparison-room"
type: example
status: fictional
---
# Synthetic Example

> [!example] All identifiers, events, records, values and dates below are fictional.

Expected document DOC-X version V2, all values abstract synthetic metadata only. "" is explicit empty; null unknown.

| Field | Expected value | Required | Ref |
|---|---|---|---|
| category-code | CAT-A | yes | BASE-1 |
| note-flag | "" | yes | BASE-2 |
| admin-id | IDX-001 | yes | BASE-3 |
| label | BLUE | yes | BASE-4 |
| extra-note | null | no | BASE-5 |

| Capture ID | Field | Version | Captured value | Ref |
|---|---|---|---|---|
| C1 | category-code | V2 | CAT-A | EV-C1 |
| C2 | note-flag | V2 | "" | EV-C2 |
| C3 | label | V1 | BLUE | EV-C3 |
| C4 | extra-note | V2 | SYNTH-TEXT | EV-C4 |

Expected category and explicit empty exactly match; missing required admin-id remains in denominator; V1 label held even same text; optional null baseline held. **2/4 required distinct keys exact=50%; one optional, unknown baseline.** If IDX-001 captured as IDX-1, mismatch (do not repair). If note-flag captured null, unknown not empty exact match. No actual scans, private data, OCR, indexing/file changes or proof of document contents.

## Related templates
- [[Templates/Expected Field Baseline|Expected Field Baseline]]
- [[Templates/Captured Field Evidence|Captured Field Evidence]]
- [[Templates/Index Field Exceptions|Index Field Exceptions]]
- [[Templates/Required Field Coverage Review|Required Field Coverage Review]]
- [[Home]]
