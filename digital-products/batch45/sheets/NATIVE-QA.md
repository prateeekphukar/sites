# Batch 45 — exact-source native Google Sheets QA

Six exact XLSX sources imported into a private synthetic QA workspace on 30 Dec 2026 IST. All six passed restored input mutations and full formula-value baseline comparisons, chart and conditional-formatting metadata. All six local dashboard renders reviewed; native visual appearance unverified. Pure symbolic arithmetic only; no actual media, audio or music.

| Workbook | SHA-256 | Restored scenarios | Formula values | CF rules | Result |
|---|---|---:|---:|---:|---|
| [timecode-2997-drop-label-index-audit](timecode-2997-drop-label-index-audit.xlsx) | `e0e2705c1f32cbe58ab2c0f6c896b020cd38e3e807baa9f3e8e2da67918186a0` | 4 | 1411 | 49 | PASS |
| [timecode-24h-single-rollover-duration-audit](timecode-24h-single-rollover-duration-audit.xlsx) | `e7ba3c73bc1f2178e4fd66890796dcaccaa0fe8a236cae46004fb436f3a433ea` | 4 | 1411 | 49 | PASS |
| [timecode-three-segment-rational-rounding-drift-audit](timecode-three-segment-rational-rounding-drift-audit.xlsx) | `9fd43d1abc84f2e3531830fc5550c0af18f64de87662cef87158586c069d8947` | 5 | 2011 | 49 | PASS |
| [timecode-preserve-count-vs-duration-ratio-audit](timecode-preserve-count-vs-duration-ratio-audit.xlsx) | `2738a711f208c86ae20c6349800a0bee4bfcbd69193a7c93eb1554f6ce11d00a` | 4 | 1611 | 49 | PASS |
| [timecode-ndf-nominal-clock-drift-audit](timecode-ndf-nominal-clock-drift-audit.xlsx) | `0ec464a664cb2cae365dc28f7a80bf6513feea51fcc6ff4ca1ef1f4533283c2f` | 4 | 1411 | 49 | PASS |
| [timecode-frame-to-sample-boundary-rational-audit](timecode-frame-to-sample-boundary-rational-audit.xlsx) | `c68ab969de526aa413f67edc7e9396d1e818569b2f9fd9ffb2ca31dc327eccdf` | 5 | 1814 | 49 | PASS |

**26 restored scenarios; 9669/9669 exact baseline values.** Static: 9,600 tracker formula cells, 384 demo values, 30 KPIs, 78 chart/cache comparisons; maximum formula length 3,760. Three-segment workbook separately verified in LibreOffice: 2,011 formula values. 72 shared normalized evidence values compared across six formats. Native Notion, n8n and AI-agent runtime not verified.

## Actual synthetic mutations

### timecode-2997-drop-label-index-audit

Baseline: `[[8,2,1,5,6],[18000,18,17982,18000,18,17982,1802,2,1800]]`.
- `"W7"` set to `17982`: actual `[[8,3,0,5,5],[18000,18,17982,18000,18,17982,1802,2,1800]]`; restored **PASS**.
- `"J6"` set to `1`: actual `[[8,1,1,6,7],["","","",18000,18,17982,1802,2,1800]]`; restored **PASS**.
- `"L6"` set to `1`: actual `[[8,1,2,5,7],[18001,18,17983,18000,18,17982,1802,2,1800]]`; restored **PASS**.
- `"G6"` set to `"B1ID*"`: actual `[[8,1,1,6,7],["","","",18000,18,17982,1802,2,1800]]`; restored **PASS**.

### timecode-24h-single-rollover-duration-audit

Baseline: `[[8,2,1,5,6],[2073601,2,3,2073601,2,3,100,0,1]]`.
- `"U7"` set to `2`: actual `[[8,3,0,5,5],[2073601,2,3,2073601,2,3,100,0,1]]`; restored **PASS**.
- `"Q6"` set to `"NO"`: actual `[[8,1,1,6,7],["","","",2073601,2,3,100,0,1]]`; restored **PASS**.
- `"L6"` set to `2`: actual `[[8,1,2,5,7],[2073602,3,4,2073601,2,3,100,0,1]]`; restored **PASS**.
- `"G6"` set to `"B1ID*"`: actual `[[8,1,1,6,7],["","","",2073601,2,3,100,0,1]]`; restored **PASS**.

### timecode-three-segment-rational-rounding-drift-audit

Baseline: `[[8,2,1,5,6],[3,3,3,9,8,1,3,3,3,9,8,1,0,0,0,0,0,0]]`.
- `"AD7"` set to `8`: actual `[[8,3,0,5,5],[3,3,3,9,8,1,3,3,3,9,8,1,0,0,0,0,0,0]]`; restored **PASS**.
- `"M6"` set to `26`: actual `[[8,1,2,5,7],[2,2,2,6,7,-1,3,3,3,9,8,1,0,0,0,0,0,0]]`; restored **PASS**.
- `"I6"` set to `0`: actual `[[8,1,1,6,7],["","","","","","",3,3,3,9,8,1,0,0,0,0,0,0]]`; restored **PASS**.
- `"G6"` set to `"B1ID*"`: actual `[[8,1,1,6,7],["","","","","","",3,3,3,9,8,1,0,0,0,0,0,0]]`; restored **PASS**.
- `"H7"` set to `"B1EV0"`: actual `[[8,1,0,7,7],["","","","","","","","","","","","",0,0,0,0,0,0]]`; restored **PASS**.

### timecode-preserve-count-vs-duration-ratio-audit

Baseline: `[[8,2,1,5,6],[25025,1001000,960000,-41000,30030,1001000,800000,-201000,30030,1001000,800000,-201000]]`.
- `"M6"` set to `30`: actual `[[8,1,2,5,7],[30030,1001000,800000,-201000,30030,1001000,800000,-201000,30030,1001000,800000,-201000]]`; restored **PASS**.
- `"M7"` set to `25`: actual `[[8,3,0,5,5],[25025,1001000,960000,-41000,25025,1001000,960000,-41000,30030,1001000,800000,-201000]]`; restored **PASS**.
- `"N6"` set to `0`: actual `[[8,1,1,6,7],["","","","",30030,1001000,800000,-201000,30030,1001000,800000,-201000]]`; restored **PASS**.
- `"G6"` set to `"B1ID*"`: actual `[[8,1,1,6,7],["","","","",30030,1001000,800000,-201000,30030,1001000,800000,-201000]]`; restored **PASS**.

### timecode-ndf-nominal-clock-drift-audit

Baseline: `[[8,2,1,5,6],[3600000,3603600,3600,3600000,3603600,3600,0,0,0]]`.
- `"T7"` set to `3600`: actual `[[8,3,0,5,5],[3600000,3603600,3600,3600000,3603600,3600,0,0,0]]`; restored **PASS**.
- `"I6"` set to `24`: actual `[[8,1,2,5,7],[4500000,4504500,4500,3600000,3603600,3600,0,0,0]]`; restored **PASS**.
- `"I6"` set to `25`: actual `[[8,1,1,6,7],["","","",3600000,3603600,3600,0,0,0]]`; restored **PASS**.
- `"G6"` set to `"B1ID*"`: actual `[[8,1,1,6,7],["","","",3600000,3603600,3600,0,0,0]]`; restored **PASS**.

### timecode-frame-to-sample-boundary-rational-audit

Baseline: `[[8,2,1,5,6],[30000,4804,24000,4805,4805,30000,4804,24000,4805,4805,30000,8008,0,8008,8008]]`.
- `"W7"` set to `4805`: actual `[[8,3,0,5,5],[30000,4804,24000,4805,4805,30000,4804,24000,4805,4805,30000,8008,0,8008,8008]]`; restored **PASS**.
- `"M6"` set to `5`: actual `[[8,1,2,5,7],[30000,8008,0,8008,8008,30000,4804,24000,4805,4805,30000,8008,0,8008,8008]]`; restored **PASS**.
- `"P6"` set to `0`: actual `[[8,1,1,6,7],["","","","","",30000,4804,24000,4805,4805,30000,8008,0,8008,8008]]`; restored **PASS**.
- `"G6"` set to `"B1ID*"`: actual `[[8,1,1,6,7],["","","","","",30000,4804,24000,4805,4805,30000,8008,0,8008,8008]]`; restored **PASS**.
- `"H7"` set to `"B1EV0"`: actual `[[8,1,0,7,7],["","","","","","","","","","",30000,8008,0,8008,8008]]`; restored **PASS**.

