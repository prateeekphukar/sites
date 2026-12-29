# Native Google Sheets sample check — 29 Dec 2026

Converted the original synthetic Utility Meter Reading Discrepancy workbook into a separate native QA copy, not a public link. Verified three tabs, native dashboard chart “Interval Evidence Outcomes by Unit”, 14 conditional format rules and numeric/list validation. All test changes to fictional records were restored.

| Scenario | Assessable intervals | Discrepancy intervals | Held intervals | Discrepancy fraction |
| --- | ---: | ---: | ---: | ---: |
| Initial imported sample | 5 | 1 | 10 | 20.0% |
| Tracker P6 59→55 (observed usage 60, tolerance 2) | 5 | 2 | 10 | 40.0% |
| P6 restored to 59 | 5 | 1 | 10 | 20.0% |
| All five previously assessable rows' H evidence type Actual→Estimated | 0 | 0 | 15 | blank/not assessable |
| H values restored | 5 | 1 | 10 | 20.0% |

Actual sample zero usage (0 vs 0, tolerance 0) and decimal equality at tolerance (0.30 observed, 0.10 reported, 0.20 tolerance) both matched. Conflicting shared reading evidence rows remained held, with dependent usage cells blank. Formula recalculation and metadata verified in native Sheets; no Google-rendered visual check. Other five workbooks are XLSX import-ready source only (gear also independently recalculated in LibreOffice). Local source dashboard PNGs are separately inspected and are not screenshots of the native QA copy.

No real meter readings, energy bills, locations, provider accounts, billing actions or sharing changes were involved.
