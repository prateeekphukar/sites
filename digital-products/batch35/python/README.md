# Peedeefff | Batch 35 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic component arithmetic in fictional gram records only. No actual recipes, preparation, feeding or fermentation timing, food safety, health, procurement, suitability, real people or external action. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer component grams and supplied ratios; exact divisibility where stated, floor basis points only for displayed total-flour ratios. Explicit zero vs unknown. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Bread Starter Hydration Substitution Equivalence Audit

Fictional record equivalence only, gram integers and supplied basis-point hydration ratios. Exact composition and component-equivalent hypothetical mass/water claims; no recipe or feeding recommendation.

Input CSV columns:

- bread-starter-hydration-substitution-equivalence-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- bread-starter-hydration-substitution-equivalence-audit.records.csv: scope version record_id admin observed_at evidence unit old_starter_mass old_hydration_bps new_hydration_bps old_fresh_water claimed_new_mass claimed_fresh_water

Example: python bread_starter_hydration_substitution_equivalence_audit.py samples/bread-starter-hydration-substitution-equivalence-audit.authorities.csv samples/bread-starter-hydration-substitution-equivalence-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/bread-starter-hydration-substitution-equivalence-audit.expected.json. Workflow diagram: diagrams/bread-starter-hydration-substitution-equivalence-audit.svg.

## Bread Total Flour Basis Hydration Salt Audit

Recorded gram integer flour/water including separately supplied starter components; total-flour denominator, floor basis points; added-only diagnostic is not accepted as full-basis. No formulation or recipe advice.

Input CSV columns:

- bread-total-flour-basis-hydration-salt-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- bread-total-flour-basis-hydration-salt-audit.records.csv: scope version record_id admin observed_at evidence unit flour water starter_flour starter_water salt claimed_total_flour claimed_total_water claimed_hydration_bps claimed_salt_bps

Example: python bread_total_flour_basis_hydration_salt_audit.py samples/bread-total-flour-basis-hydration-salt-audit.authorities.csv samples/bread-total-flour-basis-hydration-salt-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/bread-total-flour-basis-hydration-salt-audit.expected.json. Workflow diagram: diagrams/bread-total-flour-basis-hydration-salt-audit.svg.

## Bread Inverse Total Mass Percentage Closure Audit

Inverse of supplied fictional mass and component percentages; require exact whole gram divisions and compare all independent claims, not only total. No recipe or actual ingredient recommendations.

Input CSV columns:

- bread-inverse-total-mass-percentage-closure-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- bread-inverse-total-mass-percentage-closure-audit.records.csv: scope version record_id admin observed_at evidence unit total_mass hydration_bps salt_bps extra_bps claimed_flour claimed_water claimed_salt claimed_extra

Example: python bread_inverse_total_mass_percentage_closure_audit.py samples/bread-inverse-total-mass-percentage-closure-audit.authorities.csv samples/bread-inverse-total-mass-percentage-closure-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/bread-inverse-total-mass-percentage-closure-audit.expected.json. Workflow diagram: diagrams/bread-inverse-total-mass-percentage-closure-audit.svg.

## Bread Flour Class Including Starter Residual Audit

Two synthetic flour class balances, declared total and basis-point split; subtract same-class starter contribution, report signed residual and hold any negative class even if total residual positive. No actual formulation advice.

Input CSV columns:

- bread-flour-class-including-starter-residual-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- bread-flour-class-including-starter-residual-audit.records.csv: scope version record_id admin observed_at evidence unit total_flour class_a_bps starter_a starter_b claimed_fresh_a claimed_fresh_b claimed_fresh_total

Example: python bread_flour_class_including_starter_residual_audit.py samples/bread-flour-class-including-starter-residual-audit.authorities.csv samples/bread-flour-class-including-starter-residual-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/bread-flour-class-including-starter-residual-audit.expected.json. Workflow diagram: diagrams/bread-flour-class-including-starter-residual-audit.svg.

## Bread Two Stage Component Conservation Ledger

Two ordered fictional addition/removal records, removals bounded by derived prior state, compare each independent post claim. Derived state continues rather than using claim. Evidence timestamp is record metadata, not feeding or fermentation timing.

Input CSV columns:

- bread-two-stage-component-conservation-ledger.authorities.csv: scope version expected complete admin from_at observed_at evidence unit opening_flour opening_water

- bread-two-stage-component-conservation-ledger.records.csv: scope version record_id admin observed_at evidence unit stage remove_flour remove_water add_flour add_water claimed_post_flour claimed_post_water

Example: python bread_two_stage_component_conservation_ledger.py samples/bread-two-stage-component-conservation-ledger.authorities.csv samples/bread-two-stage-component-conservation-ledger.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/bread-two-stage-component-conservation-ledger.expected.json. Workflow diagram: diagrams/bread-two-stage-component-conservation-ledger.svg.

## Bread Feed Ratio Integer Reserve Closure Audit

Three explicit positive ratio weights and exact whole gram allocation; independent component claims plus used/reserved/leftover closure. Not an actual feeding formula or instruction, no safety or timing claims.

Input CSV columns:

- bread-feed-ratio-integer-reserve-closure-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- bread-feed-ratio-integer-reserve-closure-audit.records.csv: scope version record_id admin observed_at evidence unit total ratio_a ratio_b ratio_c used reserved claimed_a claimed_b claimed_c claimed_leftover

Example: python bread_feed_ratio_integer_reserve_closure_audit.py samples/bread-feed-ratio-integer-reserve-closure-audit.authorities.csv samples/bread-feed-ratio-integer-reserve-closure-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/bread-feed-ratio-integer-reserve-closure-audit.expected.json. Workflow diagram: diagrams/bread-feed-ratio-integer-reserve-closure-audit.svg.
