# Repair-counter record checks: six designed workbooks

The six original XLSX templates have 200 prepared rows each, a Start Here guide, a formula-backed Tracker, Dashboard chart and conditional formatting, editable fictional sample inputs, meaningful grouped counts and explicit evidence/identity holds. Import a copy into a private Google Sheets workspace; no accounts, credentials, repair systems, suppliers or customers are accessed by these templates.

| Workbook | Audit mechanism |
|---|---|
| [Accessory custody partition](repair-accessory-custody-partition-audit.xlsx) | Three different accessory quantities reconciled independently; excess never offsets outstanding on another alias. |
| [Revised estimate line crosswalk](repair-revised-estimate-line-decision-crosswalk.xlsx) | Exact historical decision alias/fingerprint matching across versioned snapshots; alignment is not current approval. |
| [Two-receipt hold/release closure](repair-two-receipt-hold-release-closure.xlsx) | Each cohort's physical receipt and held release reconciled separately against the order and cancellation. |
| [Two-ticket reservation release](repair-two-ticket-reservation-release-closure.xlsx) | Own reservation cap, issued versus released, remaining held and unreserved on-hand. |
| [Replacement alias lineage](repair-replacement-serial-alias-lineage-audit.xlsx) | Two independently evidenced ordered links and terminal claim checked against three symbolic aliases. |
| [Two wait reason exclusive clock](repair-two-wait-reason-exclusive-clock-audit.xlsx) | Half-open minute intervals split into approval only, parts only, both and neither, full horizon partition. |

See the six [direct dashboard previews](previews/), [formula/cache/static verification](verification.json), [native QA](NATIVE-QA.md), and independent arithmetic examples in [novelty reference](../novelty_reference.py). Regenerate locally using `python build_sheets.py` with XlsxWriter; verify `python verify_sheets.py` with openpyxl. Native visual appearance and every possible input are not verified. The ZIP convenience pack is not a new workflow count.

These are bounded fictional record-arithmetic tools, not operational repair advice, diagnostics, parts compatibility, actual serial tracking, warranty or legal decisions, customer approvals, purchasing, inventory modifications, payments or notification services. Keep actual records out of public files; never enter passwords or real personal/device identifiers into this source.
