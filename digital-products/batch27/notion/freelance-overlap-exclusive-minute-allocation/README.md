# Exclusive Minute Allocation Evidence Review

Product ID: B27-N02

Reconcile two fictional work-session overlaps into each project's exclusive and contested minutes only.

**Workflow:** Declare pair → Intersect minutes → Separate exclusive → Review contested

## Import and configure
1. Import Markdown and data.csv separately into a fresh Notion page/database, link database; native import unverified.
2. Row Title, exact aliases/revisions Text. Numeric minutes/quantities may be Number after checking zero/blank preserved. Outcome manually annotated Select, not automatic computation.
3. Combined CSV intentionally repeats expected scope/policy per observed row. Keep authoritative expected criteria and independent observations separately, never sum repeated expected values per row. Re-review underlying evidence after changes.
4. Optionally convert original SVG to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Pair key | Text |
| Work alias | Text |
| Window start | Text |
| Window end | Text |
| Project alias | Text |
| Session ID | Text |
| Evidence | Text |
| Start | Text |
| End | Text |
| Outcome | Select |

## Procedure
1. Declare one synthetic work alias and bounded half-open reporting window with complete pair affirmation. Exactly two independent session rows in declared input order, distinct project aliases; no actual worker data.
2. Validate unique admin/evidence IDs and exact work/group, integer start/end within 0..2880 and inside declared reporting window, start<end. Same project, duplicate, outside, missing or extra pair holds entire pair; no assumed clipping beyond declared window.
3. Calculate d1=end1−start1, d2 similarly, contested=max(0,min(end1,end2)−max(start1,start2)), exclusive1=d1−contested, exclusive2=d2−contested, unique union=d1+d2−contested. Verify conservation exclusive1+exclusive2+contested=union. Touching yields zero. Report separately contested not attributable; never allocate, payroll or concurrent billing.

## Suggested views (manual)
- Required groups by exact scope and key; independent sources retained separately.
- Diagnostic hold/mismatch and unclassified separate, do not infer actual balance or policy.

## Independent example proof
G1 d1/d2=60/60, overlap30, exclusive30+30, union90. G2 overlap0, exclusive30+30, union60. G3 missing ID nulls.

- Only fictional aliases and supplied record arithmetic. No actual workers/clients, surveillance or time tracking capture, payroll, tax/labor law, invoice/charge/payment/contract, currency, actual policy/rate/rounding recommendations, calendar, communication or external operation.
- Exact scope and bounded integer input (minute bounds 0..2880 unless aggregate result; reject booleans/nonfinite/fractions where integer required). User-entered simulated policies and evidence only. Half-open intervals, no DST/timezone or guessed time.
- Blank object ignored, unknown populated types outside the family-specific allowed list separately unclassified; unknown identifying required key prevents clearance. Known required key with missing admin remains held, unknown inputs not zero. Duplicate admin/evidence/keys, wrong scope/stale/conflict and malformed records held. Valid arithmetic diagnostics not proof actual work or billing.

[Batch demand references](../../DEMAND-AND-QUALITY.md). Portable Markdown/CSV kit only, no native integration or actual operation.
