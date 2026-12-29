# Move Item Condition Evidence Pair Review

Product ID: B09-P02

Pair before and after condition records by exact item alias and independent evidence, checking chronology and vocabulary before labeling recorded changes.

**Text workflow diagram:** Scope phases → Check evidence → Compare labels → Hold unknown

## Use this prompt

1. Copy `system.txt` to the system or instructions field (or paste as normal instruction if unavailable).
2. Copy `user.txt` and replace the quoted placeholders with actual valid JSON values using the input example structure. Supply the full output schema. Review every output against evidence; do not use the response as authorization to act.
3. Verify counts and all claims yourself; the sample pair is authored, not actual model inference. The test scenarios are prepared for manual review, not executed model tests.

## Variables

| Variable | What to supply |
|---|---|
| `phase_windows` | Exact move alias and non-overlapping timestamp windows with time zones for before and after, plus as-of. |
| `condition_labels` | Explicit controlled vocabulary; labels describe supplied records, not a diagnosis. |
| `rows` | Unique row refs, item alias, phase, UTC or explicit offset timestamp, condition label, evidence alias. |
| `review_scope` | Record comparison only, no real assets, liability, valuation or claims. |

## Procedure

1. Validate phase windows and normalize explicit offsets to UTC; verify each date/phase/ref and vocabulary. Identify repeated aliases across all records before grouping.
2. Group by exact item alias, retain all row refs and independent evidence aliases; hold if missing, duplicates, chronology invalid or condition evidence not usable.
3. For a valid pair, compare exact labels only. Use Unchanged or Changed, listing before/after labels and refs. For Hold, leave ambiguous labels null, explain what is missing. Identityless rows separate.
4. Summarize valid pairs, changed/unchanged and held distinct item IDs; list only evidence collection/reconciliation steps for the user.

## Guardrails and privacy

- Use exactly one valid row per item and phase. Hold missing phases, invalid timestamps/windows, repeated refs, invalid/missing evidence aliases and incompatible labels. Hold all affected groups on evidence alias reuse, even across items; no choosing latest.
- Only compare recorded condition labels from matching exact IDs; never infer a defect from filenames, unseen photos or absence. Changed does not prove cause, loss, negligence or severity.
- Require strictly later after timestamp and membership in explicitly supplied windows before as-of; no assumption about local time.
- No actual addresses, photos, insurer/customer details, valuation, liability decision, external files, messages or claims.

## Failure fallback

If windows, item context or evidence unavailable, affected items stay held; no cause or coverage conclusions. No guess.

## Illustrative example

See `example.input.json` and matching `example.output.json`: synthetic examples only, no actual user data or model runtime. `output.schema.json` defines the exact output keys. For multi-record output, preserve source aliases and separate unknowns from verified results.

## Manual scoring rubric (0–2 each)

0 = absent or wrong; 1 = partly correct; 2 = explicit and correct. Pass only if at least 7/8 and no guardrail fail; invented facts, action/booking claims, privacy breaches or unsafe conclusions automatically fail.

- Explicit time window and chronology checks.
- Valid pairs consistently require unique independent evidence.
- Changed labels distinguished from causal or liability conclusions.
- Counts reconcile and manual review steps preserve evidence refs without action.

## Test scenarios (not executed against a model)

- **One image reference reused across items:** Pair A and pair B share after evidence alias E99 → expected: Hold both A and B; do not treat the same reference as independent support.
- **Timestamp without offset:** After value 2027-01-09T14:00 with no timezone supplied → expected: Hold affected item; do not assume UTC.
- **Unknown condition:** Valid chronological independent evidence, after label missing → expected: Hold even when before label exists; do not label unchanged.

## Market context (reference only)

- [Public comparable in parent demand scan](https://www.vertex42.com/ExcelTemplates/inventory-spreadsheet.html): topic/need evidence only, no copying any listings or assets. This instruction set, data and schema are original; demand and revenue not guaranteed.
