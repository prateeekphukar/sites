# Native Google Sheets — scoped synthetic record QA

Exact source XLSX converted to private Google Sheets with invented aliases. Tabs, chart/conditional format metadata and observed effective values inspected. Native visual appearance is not asserted.

## Workout planned set record coverage

Exact source SHA-256 `fcb7599c41563564da955cf0a9fc4eff854fc7f268c69e5afd645e0430d322fb`. Three tabs, one chart, 14 Tracker conditional format rules. Baseline Dashboard C6:C11 [8,2,1,5,8,1]. Q6:Q8 Set evidenced, Set evidenced, Skipped evidenced; all known markers R=1; row205 blank.
- N7 explicit numeric 0→blank: Held invalid/missing recorded reps; R7=1; dashboard [8,1,1,6,9,1].
- Clear A6 administrative ID: Q6 Held missing record ID, R6=1 retains known required key; [8,1,1,6,9,1].
- N8 skipped numeric zero→1: Q8 Held contradictory skipped reps, [8,2,0,6,9,1].
- All original values restored after each mutation. Baseline measured ranges matched exactly. Chart categories A–D [2,1], [0,0], [0,0], [0,0].
 
No actual training, exercise recommendations, personal or health records, medical guidance, performance diagnosis or external action.

## Travel booking revision field reconcile

Exact source SHA-256 `071c82ac2a223da1e40d51e7d91ee3eb7b829fc64f823ac75962b380d6bd906e`. Three tabs, one chart, 14 Tracker conditional rules. Baseline dashboard C6:C10 [9,3,6,8,1]. Transport [1,3], lodging [1,1], other [0,1], untimed [1,1] chart; row205 blank. Source row6 declared 10:00+120min vs observed 09:00+60min equivalent normalized instant and matched booking.
- W6 observed offset 60→0 caused row6 Held normalized instant mismatch; canonical expected start 854784000, observed 854787600; dashboard [9,2,7,9,1]. Restore 60 yielded original baseline.
- Clear A6: AF6 Held missing record ID, AG6=1, canonical time fields retained, [9,2,7,9,1]. Restore R1 gave baseline. Connector read quota briefly interrupted the first attempted read of this case; original input was restored, baseline and R1 checked after backoff, then case executed again successfully.
- T8 explicit Not booked→Confirmed produced actual status Held observed status/metadata mismatch, [9,2,7,9,0]. Restore Not booked gave baseline.
No actual reservation, identity, addresses, travel guidance, platform action or booking changes. Normalized numeric timing review only; no legal, connection, availability or safety assurance.

## Wardrobe outfit item availability audit

Exact source SHA-256 `0ae932a31d5f1c0d8a4070077726e8b40e87932ee92ce5502ef0cf4bef42eb2d`. Private native import, three tabs, one chart, 14 Tracker conditional format rules. Dashboard baseline [9,1,3,5,7,1]. Chart Clothing A [1,0], Clothing B [0,2], Accessory [0,1], Other [0,0]. Row205 blank.
- O6 Available→Laundry: Q6 Laundry recorded, [9,0,4,5,7,1].
- Clear A6: Q6 Held missing record ID, R6=1 known required key, [9,0,3,6,8,1].
- N9 observed date 46422→46423: Q9 Available recorded, [9,2,3,4,6,1].
- Each isolated mutation restored the original value and all baseline ranges matched exactly. No actual people, body images, clothing sizes, style or shopping advice.

## Independent LibreOffice and visual QA

Exact external-load source SHA-256 `7876073c1b44897909323e3d0362a561845fd6f42b20278ff766a2068e5e9c05` independently recalculated by LibreOffice and all 1,417 formula-cell results matched; recalc SHA-256 `49c28f9f66ce19a3cc7bb168fa92cb321e030902c67b6d306eda3e44b845adce`. Native conversion of this specific workbook unverified.
Six final source dashboard PNGs rendered directly and visually inspected; KPI counts, chart categories and plots match specified examples. All axes start at zero and charts do not obscure breakdown tables. Across six workbooks 5,800 Tracker formulas,365 independently specified sample cells,36 KPIs and134 chart-cache/source checks. No native screenshot or exhaustive real-world correctness claim. All three native test copies private, synthetic and unshared.
