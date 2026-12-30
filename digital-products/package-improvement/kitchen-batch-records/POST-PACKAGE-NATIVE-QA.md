# Fresh native Google Sheets QA — Kitchen Batch Records B12

30 Dec 2026 IST • Shantaram. Private synthetic QA copies; no actual kitchen data, personal data or native IDs in this report. Final blank workbook bytes independently SHA-256 verified before native conversion.

| Source workbook | Exact blank SHA-256 | Full original example comparisons | Mutation and restoration comparisons |
|---|---|---:|---:|
| Recipe yield proportion scale | `4928e8a0245c6b08ec73b659f32af4fd5afdf8e8077d4d9b891ac2127a1a3b10` | 45 | 450 |
| Kitchen batch observed yield variance | `6ed92d4bdf3517a56558a2444bbf65bbe97538bf0b14b1d7339342b1ba2475b1` | 42 | 420 |

Both imports verified native, three tabs (Start Here, Tracker, Dashboard), one chart each, 13 Tracker conditional-format rules each, number/unit/date validation and formulas present. No native visual rendering or desktop Excel runtime verified. All 11 source example input rows were populated only in white input cells; each readback compared all 33 formula outputs, KPIs, and chart-source values against source caches and separately evaluated mutation expectations; true zero distinguished from blank. Full baseline 87, plus 870 mutation/restoration comparisons = **957 passed**, ten restored edge mutations. Blanks treated as missing only if absent, null or empty string, never numeric zero. Numeric tolerance 1e-9.

## Proportional quantity scale

Baseline 11 reviewed, 3 scaled, 8 held, 1 rounded zero result. Chart (scaled/held) g=1/7, ml=1/1, piece=1/0, other-defined=0/0. Row6 factor1.5 and result300, row7 explicit zero result0, row8 factor0.5 and result2. Each tested and fully restored:
- K7 0→blank: invalid quantity, numeric blank, [11,2,9,0].
- A7 R2→r1: both case-equivalent IDs held, [11,1,10,0].
- H7 P1→p1, I7 still P1: exact within-row basis mismatch; [11,2,9,0].
- H7/I7 P1→P2: both conflicting scale facts; [11,1,10,0].
- K7 0→0.0000001: positive raw input rounds to 0 at six decimals; KPI counts rounded-output zero, [11,3,8,1]. This is not a raw input-zero claim.

## Observed yield record

Baseline 11 reviewed, 3 compared, 7 held, 1 future, 1 actual-zero. Same-unit piece chart ratio0.6, portion0.8, ml/g blank. Row6 signed variance2, ratio1.2; row7 variance−10, ratio0; row8 variance−1, ratio0.8. Each tested and fully restored:
- J7 actual 0→blank: missing observation, held, [11,2,8,1,0]; piece chart1.2.
- A7 B2→b1: both case-equivalent duplicate batch IDs held, [11,1,9,1,0]; piece chart blank.
- L7 EV2→ev1: both duplicate observation evidence held, [11,1,9,1,0].
- Dashboard cutoff Jan15 2027 noon→Jan10 noon UTC: 4 future records, [11,0,7,4,0], chart blank; held rows remain held.
- J7 0→10: signed variance0, ratio1, [11,3,7,1,0], piece chart1.1.

Full example populations removed from input range only afterwards. Both readbacks restored exact initial 200-row all-input/output blank baseline; scale KPIs [0,0,0,0] and chart count zeros; variance KPIs [0,0,0,0,0], chart blank and fictional UTC cutoff serial46402.5 intact. Ten mutations and two populations restored, no test data remains. Source examples and buyer files unchanged. Native checks do not prove actual recipe results, food suitability, production or safety, nor human time savings.
