# Trip Share Records v1.1 — corrective and fresh native Google Sheets QA
30 December 2026 IST • Shantaram. Private synthetic QA uploads only; no real people, financial actions, transfers, FX or bank access. Original B14 source retained unchanged. These are arithmetic/record integrity checks, not liability/fairness/payment advice.

## Original alias discrepancy reproduced and held for repair
Original blank expense SHA e0ff8f1a315fa54cce98b00f4b9d6e2363483ba6de71eedd066635cfe5eedde5 and original blank settlement SHA 61c862bb2023b0eb9446d1717eaf856a12fc076357939ccac00337ad65636133 imported separately. Original uppercase demo 90 visible values matched; further original edge mutations and restoration passed (including share total discrepancy, nonzero opening roster, change recorded transfer, exact cutoff accepted and one second late held). However a manually defined P1 / p1 pseudo-duplicate in same expense row incorrectly returned Shares matched with [600,-600,0]; an opening roster P1 with P1→p1 incorrectly accepted self transfer. Both original native copies restored empty. This motivated targeted derivative correction; originals not sold as new QA-ready package.

## Corrected byte-final derivatives, native tests
| File | Exact corrected blank SHA256 | Baseline demo + edge/restores | Chart | Tracker CF | Restored |
|---|---|---:|---:|---:|---|
| Expense | `19c888ea411439d46fdd497e7166f02d3c88a25357191c822dd6ea4ccf00799d` | 53 +42 =95 | 1 |15|PASS|
| Settlement | `8ea38933cca01b165c1d95d819029ccc5d9311a5aeda7f2dce5507fe1706ac1f` |37 +90 =127|1|30|PASS|

Corrected demo SHA expense `997b234878fd54c5b9943715fc4beb777742bcfbd1cb85f02b19828c53e13025`, settlement `c6dc735301dc34dd3e0e16161885761f0c070df14f9a0382e028b9c9f7aa0f40`. Targeted normalized-case equality compares all expense participant duplicate, payer and net calculations, and settlement self-transfer gate; exact source preserved. See included correction trace and patch script.

Both original uppercase fictional full sample input uploads produced 53 +37 =90 corrected native outputs/status/KPI/chart values exact matching original cached outputs. Expense KPI [11,2,9] and chart counts USD [1,5], EUR [0,3], INR [1,1]. Recorded settlement opening/after P1 [-600,-300], P2 [400,200], P3 [200,100], P4 unknown blank; KPI [12,3,2,7,0]. Cutoff retained fictional UTC serial 46402.5; real usage requires independently supplied cutoff.

Six additional mutations on corrected populated native examples, each restored and compared with matching full-status/KPI/chart subset:
- I6 case-equivalent duplicate p1 → Held duplicate participant, all numeric outputs blank, [11,1,10].
- D6 payer p1 case-equivalent → matched +600,-600,0; baseline KPI.
- H6 share399 instead of400 → Held share total mismatch, blank quantities [11,1,10].
- Settlement G9 p1 (payer P1) → Held self transfer / Held transfer or roster; [12,3,1,8,0]; net P1 -500 P2 400 P3 100.
- Settlement F9 p1 → valid transfer recorded, baseline residuals.
- Opening E6 -599 (nonzero sum) → Transfer valid type but Held transfer or roster; 12 reviewed/0 accepted openings/0 recorded transfers/12 held, net/chart blank.
All 132 edge + restoration comparisons passed (42/90); 222 corrected values including baseline 90. Rechecked full 90 demo values again after restoration, not additional unique comparisons. All input and output rows across 200 prepared rows then empty, expense all three KPI zero and zero chart counts, settlement four zero KPIs plus blank net/chart, original cutoff retained. Both blank copies restored; native chart metadata verified, native visual and corrected desktop Excel runtime unverified. No actual or suggested payment routing, no financial advice and no measured time savings.
