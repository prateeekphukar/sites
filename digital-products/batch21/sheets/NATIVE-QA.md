# Batch 21 native Google Sheets QA (synthetic private copies)

Exact source XLSX files imported into native Google Sheets before release; no public native copies. Each had three tabs, one native chart metadata record and conditional-format rules. Baseline and isolated mutation KPI checks, sample rows, and empty row 205 were read in unformatted value mode; original values restored and the entire measured baseline ranges matched after every mutation. Native visual appearance is not verified.

## garden-harvest-container-net-weight-reconcile

Source SHA256: `b6a27ec3b650065c4b01762d5fb0027881e40142a9a1892355ee8674dd5b8bc2`. 28 conditional-format rules. Baseline KPIs [6,2,1,3,9,4,1,0]. Missing administrative ID retained known container key and suppressed batch arithmetic; recorded equal gross/tare gave zero, missing gross held; corrected second tare reconciled reported net.

| Mutation (Tracker cell) | Expected and observed KPI vector | Restored |
|---|---|---|
| A7 | [6,1,1,4,9,5,1,0] | yes |
| P10 | [6,2,0,4,9,5,1,0] | yes |
| Q11 | [6,3,0,3,9,4,1,0] | yes |

## translation-glossary-required-term-review-coverage

Source SHA256: `0a6c543ac90ce1f9fbee20cbbe5c47d953590a5930544f60b46042638390cd02`. 14 conditional-format rules. Baseline KPIs [8,1,1,1,5,7,1]. Mismatch→approved match, missing administrative alias retains known required term, explicit not reviewed vs unknown.

| Mutation (Tracker cell) | Expected and observed KPI vector | Restored |
|---|---|---|
| N7 | [8,2,0,1,5,7,1] | yes |
| A6 | [8,0,1,1,6,8,1] | yes |
| N8 | [8,1,1,0,6,8,1] | yes |

## art-edition-number-delivery-audit

Source SHA256: `e7a3ea74d1f450be00bfe7b1ed4a3393c9287bb4c3affc95282a010c3484126b`. 14 conditional-format rules. Baseline KPIs [7,2,5,1,8,1]. Void→delivered, missing administrative ID retains known required number; duplicate observed issue number held both claims.

| Mutation (Tracker cell) | Expected and observed KPI vector | Restored |
|---|---|---|
| L8 | [7,3,4,0,8,1] | yes |
| A6 | [7,1,6,1,9,1] | yes |
| K7 | [7,0,7,1,10,1] | yes |

Native shared read quota encountered before edition mutation; respected 60-second backoff and retried metadata/baseline. No alternate account or bypass. All nine isolated cases passed with restoration. No real data or private IDs in public note.
