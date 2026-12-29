# Garden observation, pet sitter handoffs and paper-craft kit records — six Python CLI kits

Six original, standalone Python 3.10+ standard-library programs with fictional CSV samples, hand-calculated expected JSON, diagrams and negative-case tests. They compare submitted records; they do not authenticate evidence, make recommendations about seed viability, horticultural timing, pesticides, animal health, diet, medication, dosage, safety or hazardous craft materials. They do not purchase/order/notify, change schedules, access accounts or files beyond submitted local CSVs, or establish that real actions were performed. Keep actual pet, owner, grower and participant information, location/address/access/keys and evidence private. Use synthetic opaque aliases in public examples.

## Start here

1. Copy the relevant script, described CSVs and expected JSON into a private working folder. Open a terminal there. On Windows use `py -3 -B` instead of `python3 -B` if needed.
2. Run the listed command for the fictional test. Each program runs independently with no dependencies. Replace fictional rows in a copy of the CSV while preserving the exact headers; extra columns are ignored. Export values rather than spreadsheet formulas. IDs, stages, units, scope and version labels are case-sensitive after surrounding whitespace stripping. Use distinct, stable IDs and evidence aliases.
3. `--as-of` is required. Use an explicitly offset ISO datetime such as `2027-01-01T12:00Z` or the equivalent `2027-01-01T17:30+05:30`. Use a coherent snapshot and express all recorded times precisely rather than assuming a timezone. A unique evidence reference is a supplied ID, not proof of accuracy or that a real action occurred. Retain original records and manually review unknown, unexpected, missing and held facts. Blank versus numeric zero matters.
4. Exit 0 means JSON produced, not that the review passed. Exit 2 indicates malformed CSV/header/cutoff or a whole-file failure. JSON null means unassessed; zero is numeric, not missing. To save output, redirect to a new file (e.g. `> review.json`), never an input. Do not upload actual records into public repositories.
5. Run `python3 -B -m unittest -q test_utilities.py` here. The tests exercise actual CLI processes with six independent expected fixtures and temporary negative CSV modifications. No live integration or marketplace claims.

## 1. Seed batch cumulative emergence observation

[Original process diagram](diagrams/seed_batch_emergence_observation.svg)

Record one batch with a stable ID and explicit sown seed count, plus separately dated cumulative emerged counts observed for that batch. A 0 observed count is an explicit observation, not absence of an observation. Observations are cumulative rather than new-only counts; don't sum cumulative rows. Choose one cutoff encompassing desired snapshot. Review labels are not predictions or growth advice.

```sh
python3 -B seed_batch_emergence_observation.py samples/seed-batches.csv samples/seed-observations.csv --as-of 2027-01-01T12:00Z
```

- Batches: `batch_id,cultivar,sown_count,sown_at,evidence_ref`. Sown count can be explicitly zero or blank unknown.
- Observations: `observation_id,batch_id,observed_at,cumulative_emerged,evidence_ref`. Valid observed counts are integer >=0, ordered by exact observed time from sowing through cutoff, include the exact cutoff; future observations counted separately and not included in latest value. Future count quantities aren't used, but future IDs, evidence and timestamps must be valid. A future sowing record is held, not an active denominator.
- Require exactly one source batch, unique IDs/evidence, distinct times, nondecreasing cumulative observations and counts no greater than known sown count. Conflicting observations held; no denominator for missing or zero sown count. Valid latest count may be preserved with unknown denominator but fraction stays null. No observation is `not_yet_observed`, not numeric zero.
- Example B1 4 of 10 = 0.4 from latest valid pre-cutoff observation, one future excluded; B2 explicit 0 of 8 = 0; B3 zero sown and observed zero unassessable; B4 unknown sown; B5 overcount held; B6 no observation. Not a statement about viability, climate, or how to cultivate anything.

## 2. Seedling stage quantity reconciliation

[Original process diagram](diagrams/seedling_stage_quantity_reconcile.svg)

For a cohort, use one authoritative original stage snapshot, count explicitly recorded movements/losses within the same cohort and compare against closing snapshot per stage. Separate cohort IDs are never merged. A partial stage transfer decreases one stage and increases another once; a recorded loss decreases only source stage and has distinct evidence. No transplant or growing-time recommendations.

```sh
python3 -B seedling_stage_quantity_reconcile.py samples/stage-opening.csv samples/stage-transfers.csv samples/stage-closing.csv --as-of 2027-01-01T12:00Z
```

- Opening: `cohort_id,opening_stage,opening_count,snapshot_at,evidence_ref`.
- Transfers: `transfer_id,cohort_id,from_stage,to_stage,action,quantity,recorded_at,evidence_ref`; `action=transfer|loss`. A transfer requires a different nonblank to_stage; loss requires blank to_stage. Positive integer quantity cannot exceed remaining source count. Chronological event time strictly after opening and at/before cutoff, no tied times (ambiguous order held). Entry outside window held; use a snapshot export rather than speculative future movement. Single initial cohort required; cross-cohort split/merge is intentionally unsupported and must not be encoded as an ordinary transfer.
- Closing: `cohort_id,stage,closing_count,snapshot_at,evidence_ref`. Exactly one entry per known stage at exact cutoff, including depleted stage count zero, not omission. Duplicate cohort opening, stage closing, event/evidence IDs and unknown/impossible chronology hold entire cohort. Unexpected/missing closing stage separate from unequal quantities. Opaque stage labels, not growing recommendations.
- Fixture C1 starts 10, transfers 6 tray→pot and records loss 1, reconciles tray 3 and pot 6. C2 pot observed 1 vs expected 2; C3 excessive transfer held; C4 missing pot snapshot. Does not prove physical existence/loss cause or health.

## 3. Pet sitter nonmedical routine task evidence

[Original process diagram](diagrams/pet_sitter_routine_task_evidence.svg)

Compare owner-agreed nonmedical checklist occurrences with evidence from a scheduled visit. A completed visit does not establish task completion. Use opaque pet and visit aliases; keep any real care dates/instructions and access arrangements private. Only six allowed task keys: `clean_litter_area,wash_bowl,replace_towel,record_play_session,tidy_pet_area,restock_waste_bags`. These are labels for administrative evidence, not care instructions. Do not add medication, diet, food intake, treatment, dosages or health assessment to this kit.

```sh
python3 -B pet_sitter_routine_task_evidence.py samples/routine-expected.csv samples/routine-observed.csv --as-of 2027-01-01T12:00Z
```

- Expected: `pet_alias,visit_id,task_key,window_start,window_end,expectation_ref`. Observed: `record_id,pet_alias,visit_id,task_key,state,recorded_at,evidence_ref`; state `done|skipped|unknown`.
- One expectation and at most one evidence record per occurrence (pet/visit/task). Duplicate occurrence, duplicate/out-of-window/future timestamp, invalid/unsupported task or evidence hold. Window is half-open [start,end), exact end outside; before cutoff missing evidence is pending if window hasn't elapsed (`not_due_yet`), after window it is missing. Done or skipped requires unique reference; unknown never becomes done. Unexpected observation separate. No message or schedule change.
- Fixture P1/V1 wash bowl done recorded, towel skipped, tidy unknown. P2/V2 litter area missing, play window not elapsed, waste bags at exact end held. P3 unexpected. No inference about actual completion or care quality.

## 4. Pet sitter nonmedical supply handoff evidence

[Original process diagram](diagrams/pet_sitter_supply_handoff_readiness.svg)

Compare requirements that the owner entered for a particular care period with a recorded quantity, unit and owner-defined storage/source alias. Only ordinary nonmedical item keys accepted: `waste_bags,litter_scoop,washable_bowl,towel,paper_waste_liner`. No food quantities, diet/dose guidance, health or purchase decisions. Supply amounts are user-provided values, not suggested needs.

```sh
python3 -B pet_sitter_supply_handoff_readiness.py samples/supply-requirements.csv samples/supply-handoffs.csv --as-of 2027-01-01T12:00Z
```

- Requirements: `pet_alias,care_period,item_key,required_qty,unit,source_alias,period_start,period_end,expectation_ref`. Supply records: `handoff_id,pet_alias,care_period,item_key,available_qty,unit,source_alias,recorded_at,valid_through,state,evidence_ref`.
- Exactly one requirement + one handoff per pet/period/item. Period start < end and cutoff before end. Required quantity positive integer, observed quantity integer >=0. Unit and source alias must be identical; no unit conversion. Confirmed evidence must be dated at or before cutoff, valid through cutoff and at least through the entire care period. Unsupported state (including uncertain) holds. Missing, duplicate, expired or wrong source/unit held. Recorded sufficiency is quantity arithmetic only; it does not certify supply existence, availability throughout the period, care safety or request automatic purchase.
- Fixture P1 waste bags 5 of 5 sufficient on paper, towel 1 of 2 short, litter scoop missing. P2 bowl recorded box instead of count held, liner availability expires before end held. Do not enter actual locations, key codes or contact details.

## 5. Workshop paper-craft consumable kit allocation

[Original process diagram](diagrams/workshop_consumable_kit_allocation.svg)

For confirmed workshop plans, aggregate user-declared seats and component counts with spare quantities and existing recorded reservations. All supported component keys refer to simple paper craft consumables: `paper_sheet,card_blank,paper_envelope,paper_sticker,paper_label`, unit `count` only. No hazardous tools/materials, procurement, safety or pricing advice. Optional lines require explicit intended quantity rather than inferred recommendation.

```sh
python3 -B workshop_consumable_kit_allocation.py samples/workshop-plans.csv samples/workshop-requirements.csv samples/workshop-stock.csv --as-of 2027-01-01T12:00Z
```

- Plans: `plan_id,project_id,version,participant_count,state,snapshot_at,evidence_ref`; `confirmed|tentative|cancelled`. Snapshot matches cutoff. Only confirmed plans included, with positive seat count and at least one required BOM line; others explicitly excluded.
- Requirements: `plan_id,project_id,version,component_id,unit,per_kit_qty,spare_qty,scope,evidence_ref`; scope `required|optional`. Each plan version and unique component line exact. Nonnegative integer per-kit/spare, total >0; quantity = seats × per-kit + spare. Separate required and optional totals; review total shortage including explicit optional allocations. Do not confuse participant count and component count. If any confirmed/unknown plan has invalid/duplicate/mismatched lines, aggregate demand is untrusted and withheld; no allocation claim.
- Stock: `component_id,unit,available_qty,committed_qty,snapshot_at,evidence_ref`; current recorded quantity less prior committed (which must not exceed available), same snapshot. Existing committed should exclude the new plans being reviewed to avoid double subtraction. Missing, duplicate or invalid stock yields null availability/shortage. Unrequested stock shown separately, not reviewed. No automatic orders or physical availability guarantee.
- Fixture P1 3 participants yields 7 required sheets, 3 optional stickers; P2 2 participants needs 2 more sheets and 3 envelopes including spare; P3 tentative excluded. Sheet aggregate 9 vs 8 net after commitments: short 1; envelopes and stickers no shortfall; card blanks unrequested. No aggregated other units.

## 6. Workshop individual paper-craft kit component completeness

[Original process diagram](diagrams/workshop_kit_component_completeness.svg)

Compare each explicit registered kit and selected project version against authoritative bill of materials and recorded packing evidence. This is per-kit evidence reconciliation, not aggregate allocation or actual distribution. Same simple paper components and count units as 5. Do not infer unlisted components; require a true versioned BOM before any pass.

```sh
python3 -B workshop_kit_component_completeness.py samples/kit-register.csv samples/kit-bom.csv samples/kit-packed.csv --as-of 2027-01-01T12:00Z
```

- Kit register: `kit_id,project_id,version,snapshot_at,evidence_ref` at cutoff. BOM: `project_id,version,component_id,unit,required_qty,evidence_ref`, positive integer quantity, exact current project/version, distinct component lines.
- Packed: `pack_id,kit_id,version,component_id,unit,packed_qty,recorded_at,evidence_ref`, integer >=0, one entry per component per kit. Unique evidence and pack ID, at/before cutoff. Wrong component/version/unit, duplicate or missing evidence/quantity hold. No required BOM lines gives hold, not an automatic pass. Incomplete known register or counterfeit record may not be detected. Whole kit matches only if all expected recorded component lines match and no unexpected lines.
- Fixture K1 complete recorded sheet/envelope quantities, K2 missing envelope and short sheet, K3 outdated-version envelope held and unexpected sticker, K4 no required BOM held. Does not confirm actual packed condition, certify safety, dispatch a kit, or send anything.

These independently scoped CSV formats are not guaranteed schema-compatible with other kit formats. All visuals and source implementations are original; no external account, real data or third-party art/code copied.
