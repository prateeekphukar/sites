# Native Google Sheets repair QA — attendance

29 Dec 2026. Imported corrected synthetic source appointment-attendance-outcome-audit.xlsx, SHA-256 915aad75ba01bbfac9e93da0e84c9cae45c5b64fc468e441a652a1bbff927b12. Three tabs, Recorded Outcomes by Service chart and 39 conditional formatting rules verified. No native visual rendering verification.

- Baseline Dashboard C6:C10 [3,1/3,1,150,5], Tracker G6/H6 Completed recorded/60.
- Clear A6 only (keeping B:F populated): G6 Held missing booking ID, H6=0, dashboard [2,0.5,1,90,6]. Unidentified booking excluded from eligible denominator, but held explicitly. Empty G16:H16 and G205:H205 remain blank.
- Restore A6 exact original alias, full baseline restored including original 1/3 rate.
- Prior native QA used earlier source; this test used exact corrected final source on private synthetic copy. No permission changes, no real personal data or private link. Other revised sources not native-tested unless separately stated.

## Five other exact corrected native source imports
All private synthetic imports: three tabs, chart and conditional format metadata verified. On each, clear ONLY Tracker A6 with other input cells intact, compare held outcomes and KPI values, confirm row205 blank, then restore original A6, read exact baseline. No native visual render or actual appointment/credit promise.

| Workbook and exact source SHA-256 | Status after A6 clear / dependent calculation | Dashboard baseline → mutation → restored |
|---|---|---|
| appointment-buffer-conflict-check (1c68015dcf297679717e38771197a57743dda0715025681c980209d681a88d2a) | J6/K6/M6 blank; L6 Held missing slot ID; N6 Held invalid interval; adjacent observed valid rows M7/M8=0 (not counting unidentified interval) | [3,2,3] → [0,4,4] → [3,2,3] |
| service-session-credit-reconcile (f5c8c8898471dd5265feb59e5a552018ba6e2b585da632643329b3129f923740) | N6 Held missing allowance ID, O6/P6 blank, Q6 Held input facts | [3,5,7,8] → [2,3,4,9] → [3,5,7,8] |
| appointment-confirmation-evidence-gate (bf3c9748ac8c4d900746112d9c2101f61deb714c9801a6196f5fbd9a9e5e04f7) | O6 Held missing review alias | [8,1,7] → [8,0,8] → [8,1,7] |
| appointment-reschedule-state-reconcile (3c01ca47c7766bbc827913bc3b4058f24ed3db6a2929894e452c4c9a1be87c71) | N6 Held missing review alias | [7,1,6] → [7,0,7] → [7,1,6] |
| cancelled-slot-waitlist-match (ffe1f75667ff23634c17a0ceee275468e3bc5f82df24f97b2f35fb79c3a5631c) | T6 Held missing comparison alias | [11,1,10] → [11,0,11] → [11,1,10] |

Buffer and credit Tracker conditional format rules: 78 each; confirmation, reschedule, waitlist: 39 each. All 6 exact revised Batch08 sources have native formula recalculation and restoration evidence. No file sharing changes.
