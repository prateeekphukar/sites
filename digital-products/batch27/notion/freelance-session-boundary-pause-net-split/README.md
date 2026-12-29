# Session Boundary Pause Net Split Review

Product ID: B27-N01

Compare supplied synthetic pause union and split net minutes with independent recorded side allocations; no time capture or billing.

**Workflow:** Declare boundary → Union pauses → Split net → Compare records

## Import and configure
1. Import Markdown and data.csv separately into a fresh Notion page/database, link database; native import unverified.
2. Row Title, exact aliases/revisions Text. Numeric minutes/quantities may be Number after checking zero/blank preserved. Outcome manually annotated Select, not automatic computation.
3. Combined CSV intentionally repeats expected scope/policy per observed row. Keep authoritative expected criteria and independent observations separately, never sum repeated expected values per row. Re-review underlying evidence after changes.
4. Optionally convert original SVG to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Session key | Text |
| Start | Text |
| End | Text |
| Boundary | Text |
| Record type | Text |
| Record ID | Text |
| Evidence | Text |
| Pause start | Text |
| Pause end | Text |
| Recorded before | Text |
| Recorded after | Text |
| Pause inventory complete | Text |
| Outcome | Select |

## Procedure
1. Declare: synthetic session key, integer bounds 0..2880, start<boundary<end, explicit pause inventory complete including explicit no-pauses if empty. No clock capture or timezone inference.
2. Validate: independent nested pause records with unique admin/evidence, same session, positive intervals within session, distinct IDs. Allow overlapping pauses; duplicate/unknown/outside/partial/incomplete pause evidence holds calculated values null. Independent allocation record unique admin/evidence, exact session, explicit integers before/after >=0; missing/duplicate holds compare, not inferred from total.
3. Split: on each side [start,boundary) and [boundary,end), clip each valid pause to side; union lengths via sorted merge or for two intervals length A+length B−mutual clipped intersection. Subtract side pause union from side duration; total net = before+after. Overlap counted once; touching no double subtraction.
4. Compare independently supplied side values exactly, not just total. Both match verified; known different side mismatch; invalid allocation held with valid calculated net separately if complete. No billing, allocation execution or actual work inference.

## Suggested views (manual)
- Required groups by exact scope and key; independent sources retained separately.
- Diagnostic hold/mismatch and unclassified separate, do not infer actual balance or policy.

## Independent example proof
S1 side lengths 30/30 minus 10/10=>20/20. S2 before union [1420,1440)=20, after [1440,1450)=10, net 10/20 vs recorded 15/15. S3 no pauses complete =>10/20; recorded admin missing.

- Only fictional aliases and supplied record arithmetic. No actual workers/clients, surveillance or time tracking capture, payroll, tax/labor law, invoice/charge/payment/contract, currency, actual policy/rate/rounding recommendations, calendar, communication or external operation.
- Exact scope and bounded integer input (minute bounds 0..2880 unless aggregate result; reject booleans/nonfinite/fractions where integer required). User-entered simulated policies and evidence only. Half-open intervals, no DST/timezone or guessed time.
- Blank object ignored, unknown populated types outside the family-specific allowed list separately unclassified; unknown identifying required key prevents clearance. Known required key with missing admin remains held, unknown inputs not zero. Duplicate admin/evidence/keys, wrong scope/stale/conflict and malformed records held. Valid arithmetic diagnostics not proof actual work or billing.

[Batch demand references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV kit only, no native integration or actual operation.
