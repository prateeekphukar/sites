# Batch 44 — native Google Sheets exact-source QA

Six exact XLSX workbooks imported into a private synthetic QA workspace on 30 Dec 2026 IST, actual recalculation and restored input mutations, chart/CF metadata confirmed, full formula-value baseline comparison. Direct local previews of all six dashboards rendered and read, native visual appearance unverified. No actual salon records or bookings, no treatment advice, no calendar integrations.

| Workbook | Exact source SHA-256 | Restored mutation scenarios | Formula value comparisons | Native CF rules | Result |
|---|---|---:|---:|---:|---|
| [salon-three-phase-staff-vs-station-occupancy-audit](salon-three-phase-staff-vs-station-occupancy-audit.xlsx) | `dc94dda27221ba0437499af11c2eecd90cf625db2e6b72ca7b53372bf8f01447` | 4 | 2,014 | 49 | PASS |
| [salon-two-resource-grid-slot-intersection-audit](salon-two-resource-grid-slot-intersection-audit.xlsx) | `8acc4ac52a5ce39e96c47dfc8347dc12085798a9824badc3166e9b8380929fe0` | 5 | 1,808 | 49 | PASS |
| [salon-three-request-distinct-station-matching-audit](salon-three-request-distinct-station-matching-audit.xlsx) | `df090e03742338179e973536a42e6a7078bb8aa4745a4174008539dc28863d89` | 6 | 1,811 | 97 | PASS |
| [salon-three-service-precedence-parallel-span-audit](salon-three-service-precedence-parallel-span-audit.xlsx) | `41320b1f55b5cab622c50dadf238de1ff04fcf9edbf3b27c2be7f05dc1f30974` | 4 | 2,214 | 49 | PASS |
| [salon-duration-snapshot-override-precedence-audit](salon-duration-snapshot-override-precedence-audit.xlsx) | `4737e7f187d6d863d11492a5086b07dee5b0700d7692cc6a807a4da4ce0dcf1d` | 5 | 1,611 | 65 | PASS |
| [salon-three-addon-included-minute-closure-audit](salon-three-addon-included-minute-closure-audit.xlsx) | `13796a3c7070ab3ac906ed6eda91b74d8d9a00e37ac78af43a8d9721ef808e71` | 6 | 2,211 | 49 | PASS |

**30 restored scenarios, 11,669/11,669 full formula values independently compared (including exact strings/blank).** 11,600 Tracker formula cells over 200 rows each, 423 demo values, 30 KPIs, 78 chart/cache comparisons, max formula length 5,741. Three-request/station matching separately recalculated in LibreOffice, 1,811 full formula cells matched. Shared canonical/adversarial values normalized across six output formats: 72/72 checks; valid zero no-slot with blank endpoints differs from a held malformed record. No actual native runtime for Notion, Obsidian, n8n or AI agents/prompts.

## Actual synthetic mutation checks

### salon-three-phase-staff-vs-station-occupancy-audit

Baseline KPI `[7,1,1,5,6]` and intermediate `[25,55,70,60,30,30,25,55,70,60,30,30]`.
- Cell(s) "AC7" set to 30: KPI `[7,2,0,5,5]`, intermediate `[25,55,70,60,30,30,25,55,70,60,30,30]`; restored baseline **PASS**.
- Cell(s) "O6" set to 0: KPI `[7,0,2,5,7]`, intermediate `[25,25,40,30,30,0,25,55,70,60,30,30]`; restored baseline **PASS**.
- Cell(s) "O6" set to -1: KPI `[7,0,1,6,7]`, intermediate `["","","","","","",25,55,70,60,30,30]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": KPI `[7,0,1,6,7]`, intermediate `["","","","","","",25,55,70,60,30,30]`; restored baseline **PASS**.

### salon-two-resource-grid-slot-intersection-audit

Baseline KPI `[8,2,1,5,6]` and intermediate `[25,90,3,30,60,25,90,0,"","",25,90,0,"",""]`.
- Cell(s) "Q6" set to 70: KPI `[8,1,2,5,7]`, intermediate `[25,90,0,"","",25,90,0,"","",25,90,0,"",""]`; restored baseline **PASS**.
- Cell(s) "S6" set to 80: KPI `[8,1,2,5,7]`, intermediate `[25,90,0,"","",25,90,0,"","",25,90,0,"",""]`; restored baseline **PASS**.
- Cell(s) "S6" set to 40: KPI `[8,1,2,5,7]`, intermediate `[25,90,2,40,55,25,90,0,"","",25,90,0,"",""]`; restored baseline **PASS**.
- Cell(s) "R6" set to 0: KPI `[8,1,1,6,7]`, intermediate `["","","","","",25,90,0,"","",25,90,0,"",""]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": KPI `[8,1,1,6,7]`, intermediate `["","","","","",25,90,0,"","",25,90,0,"",""]`; restored baseline **PASS**.

### salon-three-request-distinct-station-matching-audit

Baseline KPI `[7,1,1,5,6]` and intermediate `[2,"X","Y","Z",1,2,"X","Y","Z",0]`.
- Cell(s) "P6" set to 1: KPI `[7,1,1,5,6]`, intermediate `[3,"X","Y","Z",1,2,"X","Y","Z",0]`; restored baseline **PASS**.
- Cell(s) "K6" set to 0: KPI `[7,1,1,5,6]`, intermediate `[1,"X","Y","Z",1,2,"X","Y","Z",0]`; restored baseline **PASS**.
- Cell(s) "Q6" set to 0: KPI `[7,0,2,5,7]`, intermediate `[1,"Y","Z","X",0,2,"X","Y","Z",0]`; restored baseline **PASS**.
- Cell(s) "J6" set to 2: KPI `[7,0,1,6,7]`, intermediate `["","","","","",2,"X","Y","Z",0]`; restored baseline **PASS**.
- Cell(s) "AD6" set to "X": KPI `[7,0,1,6,7]`, intermediate `["","","","","",2,"X","Y","Z",0]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": KPI `[7,0,1,6,7]`, intermediate `["","","","","",2,"X","Y","Z",0]`; restored baseline **PASS**.

### salon-three-service-precedence-parallel-span-audit

Baseline KPI `[7,1,1,5,6]` and intermediate `[30,30,65,50,55,95,40,30,30,65,50,55,95,40]`.
- Cell(s) "Y7" set to 30: KPI `[7,2,0,5,5]`, intermediate `[30,30,65,50,55,95,40,30,30,65,50,55,95,40]`; restored baseline **PASS**.
- Cell(s) "U6" set to 60: KPI `[7,0,2,5,7]`, intermediate `[30,30,65,70,60,115,55,30,30,65,50,55,95,40]`; restored baseline **PASS**.
- Cell(s) "T6" set to "X": KPI `[7,0,1,6,7]`, intermediate `["","","","","","","",30,30,65,50,55,95,40]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": KPI `[7,0,1,6,7]`, intermediate `["","","","","","","",30,30,65,50,55,95,40]`; restored baseline **PASS**.

### salon-duration-snapshot-override-precedence-audit

Baseline KPI `[8,2,1,5,6]` and intermediate `[60,"provider",45,15,60,"provider",45,15,50,"appointment",45,5]`.
- Cell(s) "AA7" set to 45: KPI `[8,3,0,5,5]`, intermediate `[60,"provider",45,15,60,"provider",45,15,50,"appointment",45,5]`; restored baseline **PASS**.
- Cell(s) "N6" set to 40: KPI `[8,1,2,5,7]`, intermediate `[40,"provider",45,-5,60,"provider",45,15,50,"appointment",45,5]`; restored baseline **PASS**.
- Cell(s) "R6" set to 50: KPI `[8,1,1,6,7]`, intermediate `["","","","",60,"provider",45,15,50,"appointment",45,5]`; restored baseline **PASS**.
- Cell(s) "Q6" set to "PRESENT": KPI `[8,1,1,6,7]`, intermediate `["","","","",60,"provider",45,15,50,"appointment",45,5]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": KPI `[8,1,1,6,7]`, intermediate `["","","","",60,"provider",45,15,50,"appointment",45,5]`; restored baseline **PASS**.

### salon-three-addon-included-minute-closure-audit

Baseline KPI `[7,1,1,5,6]` and intermediate `[0,10,0,10,50,3,1,0,10,0,10,50,3,1]`.
- Cell(s) "AK7" set to 50: KPI `[7,2,0,5,5]`, intermediate `[0,10,0,10,50,3,1,0,10,0,10,50,3,1]`; restored baseline **PASS**.
- Cell(s) "T6" set to 0: KPI `[7,0,1,6,7]`, intermediate `["","","","","","","",0,10,0,10,50,3,1]`; restored baseline **PASS**.
- Cell(s) "V6" set to 0: KPI `[7,0,2,5,7]`, intermediate `[0,0,0,0,40,1,1,0,10,0,10,50,3,1]`; restored baseline **PASS**.
- Cell(s) "W6" set to 0: KPI `[7,0,1,6,7]`, intermediate `["","","","","","","",0,10,0,10,50,3,1]`; restored baseline **PASS**.
- Cell(s) "G6" set to "B1ID*": KPI `[7,0,1,6,7]`, intermediate `["","","","","","","",0,10,0,10,50,3,1]`; restored baseline **PASS**.
- Cell(s) "H7" set to "B1EV0": KPI `[7,0,0,7,7]`, intermediate `["","","","","","","","","","","","","",""]`; restored baseline **PASS**.

Bounded fictional minutes and aliases only, not actual staff or service scheduling recommendations, treatment, customer data, booking, or approval. All source snapshots preserved.

