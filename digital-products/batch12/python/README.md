# Recipe and kitchen yield records, language learning evidence, knitting measurements and row records — 6 Python CLI kits

Six original standalone Python 3.10+ standard-library programs. Each reads submitted UTF-8 CSV files and prints deterministic JSON to stdout. No packages, network, account actions, messages, purchases, recipes, instructions for cooking, food safety/diet/nutrition advice, claims of language proficiency, knitting patterns, fit/needle/yarn recommendations or physical safety judgments. All sample data is fictional and intentionally includes negative cases. Keep real personal data, learning records, private evidence, recipe content and files private.

## Start here

1. Copy the chosen script, its example CSVs, expected JSON and this guide into a private working folder. Open a terminal there. Windows users can substitute `py -3 -B` for `python3 -B`.
2. Run the documented command for the fictional example. Replace sample rows in copies, preserving headers and using literal values, not spreadsheet formulas. IDs, version, basis, unit and context alias labels are case-sensitive, surrounding whitespace trimmed. Unique evidence aliases are supplied records and not authenticated content. Opaque labels do not imply actual recipes, corrected language, knitting patterns or actions.
3. Use explicit timezone-aware `--as-of` (for example 2027-01-01T12:00Z or 2027-01-01T17:30+05:30). For snapshot inputs explicitly match cutoff; event dates must contain actual offsets. Do not infer timestamps or missing quantities.
4. Quantities where fractions are permitted accept nonnegative bounded decimal strings with up to six decimal places, no exponent/comma, and use Decimal arithmetic at precision 50. Outputs use six decimal places, rounded half-even, represented as **strings** to preserve decimal display. Calculate before rounding; do not reuse a rounded display factor for subsequent calculations. Integer rows/stitches are positive where specified. True zero is valid only in the documented fields, and explicit unknown/unassessed/held never equals zero. JSON null means not assessable. Never combine unrelated units or ratio grains or assume status equals a literal action.
5. Exit 0 means review JSON produced, not cleared or verified in the real world. Exit 2 means malformed input/cutoff or whole-file issue. Redirect stdout only to a new filename (e.g. `> review.json`), never an input file. No input is modified.
6. Run `python3 -B -m unittest -q test_utilities.py` in this directory to exercise each actual entrypoint against independent exact sample expectations and synthetic failure mutations.

## 1. Recipe comparable yield proportion scaling

[Original process diagram](diagrams/recipe_yield_proportion_scale.svg)

Record the intended base and target yields and comparable unit + portion basis. If the user explicitly entered an ingredient quantity for the selected recipe version, multiply that quantity by target/base. This is arithmetic only, not a recipe or validation of a recipe, no advice on density or conversions between volume, mass or portions. Zero ingredient quantity is legitimate, not missing; base/target must be positive.

```sh
python3 -B recipe_yield_proportion_scale.py samples/recipe-yields.csv samples/recipe-ingredients.csv --as-of 2027-01-01T12:00Z
```

- Recipes: `recipe_id,version,base_yield,base_unit,base_basis,target_yield,target_unit,target_basis,snapshot_at,evidence_ref`. Exactly one record per recipe and matching cutoff.
- Ingredients: `recipe_id,version,ingredient_id,quantity,unit,evidence_ref`. Nonnegative decimal quantity, exact version, unique ingredient ID and supplied evidence reference. Ingredient output carries its input unit unchanged. Base yield vs target yield both positive, with exact matching unit and basis. A mixed unit or different portion basis is held rather than guessed.
- Any missing/duplicate/invalid item or header master holds the recipe, so no partially scaled list is presented as successful. No unit conversion, no substitutions, no cooking technique/safety or serving-size recommendation. Check figures yourself before any real use.
- Fixture R1 base 4 target 6 gives factor 1.5; ingredient 120.5→180.75 g and zero→zero; R2 basis mismatch, R3 zero base, R4 stale ingredient version all held. R5 base 3 target 5, 6 ml→10 ml using full precision rather than displayed factor 1.666667.

## 2. Kitchen batch observed yield variance

[Original process diagram](diagrams/kitchen_batch_observed_yield_variance.svg)

Compare an explicit planned yield against the recorded observed result of one specific batch/revision. Quantities are supplied by the user and do not indicate whether preparation is appropriate or safe. No recipe assumptions, food safety or dietary conclusions.

```sh
python3 -B kitchen_batch_observed_yield_variance.py samples/batch-plans.csv samples/batch-outcomes.csv --as-of 2027-01-01T12:00Z
```

- Plans: `batch_id,revision,planned_qty,unit,portion_basis,planned_at,evidence_ref`; one plan per batch, known positive quantity, plan time no later than cutoff.
- Outcomes: `observation_id,batch_id,revision,actual_qty,unit,portion_basis,observed_at,evidence_ref`; one observed quantity per batch, nonnegative decimal including explicit 0. Exact revision/unit/basis and plan time <= observed time <= cutoff. Missing actual, no outcome, unknown/impossible/duplicate record and wrong basis held or reported separately.
- Signed variance = actual − planned; actual-to-plan ratio = actual/planned; variance-to-plan ratio = (actual − planned)/planned. Unit preserved at batch grain, don't aggregate unlike quantities. If actual not observed no ratios; zero actual produces -planned, ratio 0, variance ratio -1. Negative/positive deviation is descriptive only, not a recommendation.
- Fixture B1 8 vs10 (variance -2; actual/plan 0.8), B2 12 vs10 (+2; 1.2), B3 explicit zero (-10; ratio0), B4 missing actual, B5 revision mismatch, B6 no observation, B7 unexpected observation. No live data, waste or safety estimate.

## 3. Language scenario required intent evidence

[Original process diagram](diagrams/language_scenario_intent_evidence.svg)

Define explicit required intent aliases for a particular manually authored scenario version, then separately record the evaluator's outcome for each required intent during a specific attempt. This checks evidence coverage, not the content of utterances or the proficiency of a person. It is a separate administrative review, not language instruction, grading scale, test certification or assurance of fluency. No actual learner record or conversation needed.

```sh
python3 -B language_scenario_intent_evidence.py samples/scenario-attempts.csv samples/scenario-requirements.csv samples/scenario-evaluations.csv --as-of 2027-01-01T12:00Z
```

- Attempts: `attempt_id,scenario_id,version,attempted_at,evidence_ref`. One attempt row, timestamp <= cutoff. Required intent catalog: `scenario_id,version,intent_id,evidence_ref`: at least one unique required intent for exact scenario version, no duplicate requirement or evidence reference.
- Evaluations: `evaluation_id,attempt_id,scenario_id,version,intent_id,outcome,evaluated_at,evidence_ref`; outcome `demonstrated|not_demonstrated|unassessed`. One evaluation per attempt+intent, correct version, evaluation at/after attempt and no later than cutoff, unique IDs. For demonstrated/not_demonstrated require explicit unique evidence ref; unassessed is explicit but not assessed and may have blank reference. Missing, wrong version, duplicate, held and unexpected intent appear separately.
- Denominator = unique authoritative required intent count, never number of evaluations. Verified assessed count includes documented demonstrated and not_demonstrated; demonstrated count is a subset. Assessment coverage = verified assessed/required; demonstrated fraction = demonstrated/required. Missing/invalid catalog means null denominator and ratios; no automatic pass from zero requirements. Even 1.0 coverage does not mean all intents demonstrated or learner proficiency.
- Fixture A1 assessed all 3, 2 demonstrated (coverage1, fraction0.666667); A2 1 assessed of3, wrong version, missing and unexpected intent. A3 required inventory absent, held with null ratios.

## 4. Language correction recurrence in new contexts

[Original process diagram](diagrams/language_correction_recurrence_check.svg)

Track a verified baseline correction/error key and later independently evaluated occurrences in different context aliases. Do not re-use baseline context, evidence or prior timestamp. The script never infers correctness from language content, evaluates an actual learner's speech, predicts future progress or assigns proficiency. Evaluator supplies the judgement explicitly.

```sh
python3 -B language_correction_recurrence_check.py samples/correction-baselines.csv samples/correction-observations.csv --as-of 2027-01-01T12:00Z
```

- Baselines: `correction_id,learner_alias,error_key,baseline_context,baseline_at,outcome,evidence_ref`, exactly one verified_correction baseline, unique reference, timestamp <= cutoff. Learner alias is fictional (real PII not included).
- Later observations: `observation_id,correction_id,learner_alias,error_key,later_context,observed_at,evaluator_outcome,evidence_ref`; outcomes `recurrence|corrected|unassessed`. Match correction+learner+exact error key; later context distinct from baseline and from other observations for that correction, unique observation IDs and explicit unique refs for assessed outcomes. Require strict baseline_at < observed_at <= cutoff. Unassessed not counted as verified. Future/time conflicts, repeated context/replayed baseline, invalid keys and invalid baseline held, not construed as corrected.
- Output each observation, assessed count (recurrence+corrected) and recurrence count. These are record counts only, not ability, grades or an automatic learning recommendation. No baseline or no later evidence is unknown, not evidence a correction persisted.
- Fixture C1 two independent new contexts, one recurrence and one corrected; C2 repeated baseline context, equal baseline timestamp, unassessed and wrong error key, all excluded from assessed count; C3 no reassessment; C4 invalid baseline. No actual evaluation model or external action is executed.

## 5. Knitting swatch gauge comparison

[Original process diagram](diagrams/knitting_swatch_gauge_comparison.svg)

Record independent stitch and row counts and measured positive spans in a single explicit unit, then compare them normalized to the user's specified reference spans for each axis. No inch/centimeter conversion, pattern, garment fit, tension, needle/yarn recommendation or estimate of future results.

```sh
python3 -B knitting_swatch_gauge_comparison.py samples/gauge-targets.csv samples/gauge-observations.csv --as-of 2027-01-01T12:00Z
```

- Targets: `swatch_id,version,unit,target_stitches,stitch_ref_span,target_rows,row_ref_span,snapshot_at,evidence_ref`; positive integer target stitch/row counts, positive decimal reference spans, snapshot exactly cutoff.
- Observations: `record_id,swatch_id,version,unit,stitch_count,stitch_span,row_count,row_span,observed_at,evidence_ref`; positive counts/spans, same measurement unit and version, unique record/evidence and observed time <= cutoff. Wrong unit/version, duplicate, zero/unknown or negative spans, invalid counts or missing record held. No assumption axes have same span.
- Normalized stitches = observed stitches × target stitch reference span / observed stitch span. Normalized rows = observed rows × target row reference span / observed row span. Signed deviations are normalized value minus corresponding target count, calculated before display rounding. The numbers do not confirm actual fit or technique.
- Fixture S1 normalized 20 stitches over 10 cm and 30 rows over 12 cm, both deviations 0. S2 normalized 22 and 27: signed deviations +2 and -3. S3 unit mismatch, S4 zero span, S5 observation absent. No actual physical observations.

## 6. Knitting section row progress reconciliation

[Original process diagram](diagrams/knitting_section_row_progress_reconcile.svg)

Declare section/version and required inclusive row interval; record completed **inclusive** ranges as evidence. The program reconciles interval bounds/counts, not actual knitted fabric or instructions for making rows, patterns, fitting changes or what to knit next. Distinguish a documented zero progress state from unobserved or unknown progress.

```sh
python3 -B knitting_section_row_progress_reconcile.py samples/row-sections.csv samples/row-records.csv --as-of 2027-01-01T12:00Z
```

- Sections: `section_id,version,first_row,last_row,snapshot_at,evidence_ref`; positive integer start/end, first <= last, exactly one section/version and snapshot timestamp cutoff. Required row count = last − first +1.
- Records: `record_id,section_id,version,state,first_row,last_row,recorded_at,evidence_ref`; `completed` with inclusive first/last within declared bounds, or a single `zero_recorded|unknown` with blank interval and explicit evidence reference. Exact section version, unique record/evidence and recorded timestamp <= cutoff. Duplicate/overlapping/out-of-range intervals, wrong version, unknown mixed with completed records, repeated zero/unknown markers and undeclared section held.
- Sort by first row; adjacent intervals (end+1 equals next start) count without overlap; any shared row or out-of-bounds interval holds whole section rather than silently deduplicating. Gaps are missing recorded ranges only, not craft instructions. Fraction = unique documented completed count / required count. Explicit zero completed has 0.0 and entire gap, unknown/unobserved/null required or conflict yields null and no misleading gap count.
- Fixture S1 adjacent 1–5 and 6–10 gives 10/10, no gaps. S2 2–4 and8–9 gives 5/10 with [1,1], [5,7], [10,10] gaps. S3 overlap held, S4 explicit zero, S5 unknown, S6 no observation, S7 wrong version held. Never infer actual physical completion.

All six CSV schemas are bounded and intentionally distinct across workflows. Other formats may use different structures or semantics. No automatic cross-format compatibility or model/runtime claims. Diagrams are original, explanatory graphics; synthetic fields carry no real identities or protected patterns/recipes.
